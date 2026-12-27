"""Draws the pictures of a building manual as small vector PDFs. ldraw_tools/instructions.py runs it with x2cad's own Python.

    python draw.py JOBS.json FOLDER

JOBS.json: {"model": path, "sections": {id: {"parts": [[number, colour, x, y, z, a..i]], "wrong": [index]}},
"steps": [{"section": id, "start": n, "end": n, "size": [mm, mm]}], "icons": {name: {"section" or "part": ..., "size": [mm, mm]}}}.
A step shows the parts before `end`, those from `start` on as new. Writes step-N.pdf, icon-NAME.pdf and looks.json.
"""
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
import json
import multiprocessing
from pathlib import Path
import sys

import numpy as np
import pymupdf

sys.path.insert(0, str(Path(__file__).parent.parent / 'schematics'))
from _model import mark  # noqa: E402
from x2cad import Plot, bricks as b, hpgl_to_svg  # noqa: E402
from x2cad.occlusion import nearest  # noqa: E402

# (degrees from above, degrees around). The first one is the usual view.
LOOKS = (30, 45), (30, -45), (30, 135), (30, -135), (-30, 45)
BELOW = 0.6  # The view from below must be this much better: a builder has to turn the model over
STAY = 0.5  # The view stays while it shows the new parts at least this well, compared with the best one
SAMPLES = 10  # Points across and down each new part
JUDGED = 40  # New parts looked at, at most, to choose a view
NEW = '#00D020'  # The outline of new parts. Magenta is for misplaced ones
THIN, THICK = 0.09, 0.22  # mm
STEP_SCALE, ICON_SCALE = 0.9, 0.5  # At most, compared with real bricks
MARGIN = 0.5  # mm


def seen_from(parts, look, studs=True):
    """The triangles of each part as a view shows them."""
    matrix = np.array(b.ldraw.view_matrix(*look))
    shape = lambda number: b._shape(number, studs) if len(b._shape(number, studs).triangles) else b._shape(number, True)
    return [(shape(p.number).triangles @ np.array(p.matrix).T + p.at) @ matrix.T for p in parts]


def shown(parts, start, look):
    """How much of each new part a view shows: the share of the points of a grid over it."""
    triangles = seen_from(parts, look, studs=False)
    judged = np.unique(np.linspace(start, len(parts) - 1, JUDGED).astype(int))
    owners = np.repeat(np.arange(len(parts)), [len(t) for t in triangles])
    fractions = (np.arange(SAMPLES) + 0.5) / SAMPLES
    grid = np.stack(np.meshgrid(fractions, fractions), -1).reshape(-1, 2)
    points = [low + (high - low) * grid for t in (triangles[i] for i in judged)
              for low, high in [(t[:, :, :2].min((0, 1)), t[:, :, :2].max((0, 1)))]]
    found = nearest(np.concatenate(points), np.concatenate(triangles)).reshape(-1, len(grid))
    return ((found >= 0) & (owners[found] == judged[:, None])).mean(1)


def choose_looks(steps):
    """The view of each step of one submodel. It changes only when it hides new parts that another view shows,
    or to turn the model upright again."""
    chosen, look = [], LOOKS[0]
    for parts, start in steps:
        shares = {view: shown(parts, start, view) for view in LOOKS}
        score = {view: share.mean() * (BELOW if view[0] < 0 else 1) for view, share in shares.items()}
        best = max(LOOKS, key=score.get)
        hidden = {view: (share < 0.02).sum() for view, share in shares.items()}
        if score[look] < STAY * score[best] or start and hidden[look] > hidden[best] or look[0] < 0:
            look = best
        chosen.append(look)
    return chosen


def draw(target, parts, look, size, largest, *, start=0, wrong=(), tight=False):
    """One picture as a PDF of this size in mm. `tight` cuts it to what is drawn."""
    points = np.concatenate(seen_from(parts, look)).reshape(-1, 3)[:, :2]
    low, high = points.min(0), points.max(0)
    wide, tall = np.maximum(high - low, 1) * b.LDU
    scale = min((size[0] - 2 * MARGIN) / wide, (size[1] - 2 * MARGIN) / tall)
    scale = min(largest, 1.25 ** np.floor(np.log(scale) / np.log(1.25)))  # The size changes seldom from step to step
    if tight:
        size = wide * scale + 2 * MARGIN, tall * scale + 2 * MARGIN
    plot = Plot(*map(float, size))
    plot.pen(1, color='black', width=THICK)
    plot.pen(2, color='black', width=THIN)
    view = b.View(plot, (0, 0), float(scale), look, thick=1, thin=2)
    middle = (low + high) / 2
    view.origin = size[0] / 2 - view.length(middle[0]), size[1] / 2 + view.length(middle[1])
    view.draw(parts, fill=True)
    if start:
        plot.pen(3, color=NEW, width=0.5)
        view.thick = 3
        view.draw(parts[start:], among=parts)
        view.thick = 1
    mark(view, [replace(parts[i], color=0x2FF00FF) for i in wrong])
    svg = hpgl_to_svg(plot.hpgl(), page_size_mm=plot.page)
    with pymupdf.open(stream=svg.encode(), filetype='svg') as drawing:
        target.write_bytes(drawing.convert_to_pdf())


def main(jobs, folder):
    jobs, folder = json.loads(Path(jobs).read_text()), Path(folder)
    b.model(jobs['model'])  # So that x2cad knows the parts that the file brings along
    place = lambda row: b.part(row[0], row[2:5], row[1], matrix=row[5:])
    sections = {name: [place(row) for row in section['parts']] for name, section in jobs['sections'].items()}
    wrong = {name: section['wrong'] for name, section in jobs['sections'].items()}
    icons = {name: ([b.part(*icon['part'][:1], (0, 0, 0), icon['part'][1])], []) if 'part' in icon
             else (sections[icon['section']], wrong[icon['section']]) for name, icon in jobs['icons'].items()}
    for number in {part.number for parts in [*sections.values(), *(i[0] for i in icons.values())] for part in parts}:
        b._shape(number, True), b._shape(number, False)  # Read once, here, for all processes
    groups = defaultdict(list)
    for number, step in enumerate(jobs['steps']):
        groups[step['section']].append((number, step))
    with ProcessPoolExecutor(jobs['processes'], mp_context=multiprocessing.get_context('fork')) as pool:
        found = pool.map(choose_looks, [[(sections[name][:step['end']], step['start']) for _, step in group]
                                        for name, group in groups.items()])
        looks = {number: look for group, chosen in zip(groups.values(), found) for (number, _), look in zip(group, chosen)}
        work = [(len(icons[name][0]), folder / f'icon-{name}.pdf', *icons[name][:1], LOOKS[0], icon['size'], icon.get('scale', ICON_SCALE),
                 dict(wrong=icons[name][1], tight=True)) for name, icon in jobs['icons'].items()]
        work += [(step['end'], folder / f'step-{number}.pdf', sections[step['section']][:step['end']], looks[number], step['size'], STEP_SCALE,
                  dict(start=step['start'], wrong=[i for i in wrong[step['section']] if i < step['end']])) for number, step in enumerate(jobs['steps'])]
        # The largest pictures first, so that no process is left with one at the end.
        for job in [pool.submit(draw, *arguments, **options) for _, *arguments, options in sorted(work, key=lambda w: -w[0])]:
            job.result()
    (folder / 'looks.json').write_text(json.dumps([looks[number] for number in range(len(looks))]))


if __name__ == '__main__':
    main(*sys.argv[1:])
