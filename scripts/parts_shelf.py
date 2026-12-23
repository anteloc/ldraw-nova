"""Choose the parts agents see first, from what official sets use and how they connect.

    .venv/bin/python scripts/parts_shelf.py          # ldraw_tools/data/parts-shelf.json
    .venv/bin/python scripts/parts_shelf.py --gaps   # also list used parts that no stud holds

The shelf is about 300 parts that official buildings use. The reserve is every
other part that official sets use and connect by a stud. `search parts` ranks
both first. Three rules decide, so the lists need no upkeep by hand:

- real: a current part from parts/, without print, sticker, figure or Duplo
- used: in at least 3 models (reserve), or by rank in the 26 building sets (shelf)
- proven: its stud or socket meets another part's at least 3 times

Window panes, doors and drawers have no studs. They join the shelf as kits:
the pose they repeat in their frame, if the two parts do not interpenetrate
there. Regenerate after a library, shadow, connection_adapter.py or
placement.py change.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
import multiprocessing
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ldraw_tools.common import DATA, atomic_write, get_parts, library_path, models_path  # noqa: E402
from ldraw_tools.document import parse_source  # noqa: E402
from ldraw_tools.part_metadata import descriptions  # noqa: E402
from ldraw_tools.placement import interfaces  # noqa: E402

OUTPUT = DATA / 'parts-shelf.json'
BUILDINGS = '''10176 10182 10185 10190 10197 10218 10224 10243 10246 10251 10264 10270 10278 10297
               21318 21325 31009 31025 31038 31048 4954 4956 5766 5771 5891 6080'''.split()
SHELF, PROVEN, RESERVE_MODELS = 300, 3, 3
WORKERS = 8
OTHER_THEMES = re.compile(r'minifig|sticker|figure|animal|duplo|electric|motor|znap|fabuland|scala|belville|modulex'
                          r'|\btrain\b|\bpattern\b', re.I)
FITTED = re.compile(r'\b(glass|pane|door|drawer|shutter)\b', re.I)
FRAME = re.compile(r'\b(window|door|container|cupboard)\b', re.I)

# First match wins, except that a part with side studs is for sideways building whatever its name.
JOBS = [
    ('openings', r'window|door|glass|shutter|pane\b'),
    ('arches', r'\barch\b'),
    ('rails and fences', r'fence|railing|lattice|ladder|\bbar  ?\d+ x'),
    ('plants', r'plant|flower|leaves|petals'),
    ('clips, bars and hinges', r'clip|handle|\bbar\b|hinge|antenna|lever'),
    ('texture', r'grille|\blog\b|embossed|palisade|profile|masonry|^brick.*groove|corrugated|fluted'),
    ('panels', r'^panel'),
    ('curves and round', r'round|curved|cylinder|cone|dish|dome|barrel'),
    ('slopes', r'slope|wedge|roof'),
    ('tiles', r'^tile'),
    ('plates', r'plate|^wing'),
    ('bricks', r'brick'),
]


def library_index():
    """(installed titles by code, database codes that are p/ fragments, renamed database codes)."""
    known = {part.removesuffix('.dat'): title for part, title in descriptions().items()}
    fragments = sorted({p.stem.casefold() for p in (library_path() / 'p').glob('*.dat')} & known.keys())
    titles = {code.casefold(): ' '.join(title.split()) for code, title in _parts.by_code.items()}
    # The database still describes these as current parts; the library has renamed them.
    moved = {code: canonical(code, titles) for code, title in sorted(titles.items())
             if title.startswith('~Moved to') and not known.get(code, '~').startswith('~')}
    return titles, fragments, moved


def canonical(code, titles):
    """The current, unprinted mould behind a code."""
    for _ in range(4):
        moved = re.match(r'~Moved to (\S+)', titles.get(code, ''))
        printed = re.match(r'^(\d+[a-z]?(?:c\d+)?)p[a-z0-9]+$', code)
        if moved:
            code = moved[1].casefold()
        elif printed and printed[1] in titles:
            code = printed[1]
        else:
            break
    return code


def real(code, titles):
    return code in titles and titles[code][0] not in '~=_|' and not OTHER_THEMES.search(titles[code])


def fitted(code, titles, table):
    """A pane, door or drawer: it sits in a frame and has no socket of its own."""
    return bool(FITTED.search(titles.get(code, ''))) and 'sockets' not in table.get(code, {})


def placements(path, titles):
    rows = []
    for o in parse_source(path).iter_occurrences(include_steps=False):
        rows.append((canonical(o.part_code.casefold(), titles), np.array(o.matrix.rows, float),
                     np.array([o.position.x, o.position.y, o.position.z], float)))
    return rows


def connectors(code):
    try:
        data = interfaces(_parts, code)
    except Exception:  # A file the library cannot expand has no evidence to offer.
        return code, None
    return code, data


def matings(rows, table):
    """Yield (rider, support) row indices whose socket and stud meet, opposed, within 0.6 LDU."""
    studs, sockets = defaultdict(list), []
    for index, (code, matrix, position) in enumerate(rows):
        for kind, local in table.get(code, {}).items():
            points, axes = position + local['at'] @ matrix.T, local['axis'] @ matrix.T
            for point, axis in zip(points, axes):
                if kind == 'studs':
                    studs[tuple(np.round(point).astype(int))].append((index, point, axis))
                else:
                    sockets.append((index, point, axis))
    near = [(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1)]
    for rider, point, axis in sockets:
        cell = np.round(point).astype(int)
        for step in near:
            for support, at, up in studs.get(tuple(cell + step), ()):
                if support != rider and np.abs(at - point).max() < 0.6 and up @ axis < -0.99:
                    yield rider, support


def evidence(job):
    """What one model shows: placements per part, seats, neighbours and poses of fitted parts."""
    path, titles, table = job
    try:
        rows = placements(path, titles)
    except Exception:  # Some source models are malformed; the others outvote them.
        return None
    uses, seated, below, above = Counter(r[0] for r in rows), Counter(), Counter(), Counter()
    met = set(matings(rows, table))
    for rider, support in met:
        below[rows[rider][0], rows[support][0]] += 1
        above[rows[support][0], rows[rider][0]] += 1
    seated.update(rows[i][0] for i in {i for pair in met for i in pair})
    poses = Counter()
    for code, matrix, position in rows:
        if not fitted(code, titles, table):
            continue
        frames = [(np.linalg.norm(position - r[2]), j) for j, r in enumerate(rows)
                  if FRAME.search(titles.get(r[0], '')) and not fitted(r[0], titles, table)]
        distance, j = min(frames, default=(np.inf, None))
        if distance <= 80:
            frame, turned, origin = rows[j]
            at = tuple(int(v) for v in np.round(turned.T @ (position - origin)))
            turn = tuple(float(v) for v in (np.round(turned.T @ matrix, 1) + 0.0).ravel())
            poses[code, frame, at, turn] += 1
    return Path(path).stem, uses, seated, below, above, poses


def clean_poses(poses):
    """The poses at which a part does not cut into its frame, measured by ldraw-mujoco."""
    lines = ['0 Fitted parts in their frames']
    for column, (code, frame, at, turn) in enumerate(poses):
        x = 1000 * column
        lines += [f'1 15 {x} 0 0 1 0 0 0 1 0 0 0 1 {frame}.dat',
                  f'1 4 {x + at[0]} {at[1]} {at[2]} {" ".join(map(str, turn))} {code}.dat']
    with TemporaryDirectory() as folder:
        model, report = Path(folder) / 'kits.ldr', Path(folder) / 'report.json'
        model.write_text('\n'.join(lines) + '\n')
        run = subprocess.run([ROOT / 'bin/ldraw-mujoco', 'interference', model, '--library', library_path(), '--report', report],
                             capture_output=True, text=True)
        if not report.is_file():
            raise SystemExit(f'ldraw-mujoco interference failed: {run.stderr or run.stdout}')
        pairs = json.loads(report.read_text())['pairs']
    cut = {(part['line'] - 2) // 2 for pair in pairs for part in pair['parts']}
    return [pose for column, pose in enumerate(poses) if column not in cut]


def choose_kits(poses, codes, titles):
    """Per fitted part, its most common clean pose, and a second one in the same frame if about as
    common: a door hung on the other side."""
    seen = {pose: n for pose, n in poses.most_common() if n >= 5 and pose[0] in codes and real(pose[1], titles)}
    kits = {}
    for pose in clean_poses(list(seen)):
        code, frame, at, turn = pose
        kit = kits.setdefault(code, [])
        if not kit or len(kit) < 2 and kit[0]['frame'] == frame and seen[pose] >= kit[0]['seen'] / 2:
            kit.append(dict(frame=frame, at=list(at), matrix=[list(turn[i:i + 3]) for i in (0, 3, 6)], seen=seen[pose]))
    return kits


def job(title, studs):
    name = next((name for name, pattern in JOBS if re.search(pattern, title, re.I)), 'other')
    if name != 'openings' and any(face not in {'-Y', '+Y'} for face in studs):
        return 'sideways building'
    return name


def traits(data):
    """Words for what a part does, so a search can ask for it."""
    studs, sockets = ({r['face'] for r in data[k]} for k in ('studs', 'sockets'))
    side = {'+X', '-X', '+Z', '-Z'}
    other = ' '.join(data['other'])
    return [word for word, holds in [
        ('side studs', studs & side), ('smooth top', '-Y' not in studs and '+Y' in sockets),
        ('studs below', '+Y' in studs), ('side sockets', sockets & side),
        ('clip', 'clip' in other), ('bar', 'bar' in other), ('hinge', 'hinge' in other)] if holds]


def main():
    global _parts
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--gaps', action='store_true', help='List used parts with no proven stud or socket')
    args = parser.parse_args()
    _parts = get_parts()
    titles, fragments, moved = library_index()
    paths = sorted(models_path().glob('*.mpd'))
    fork = multiprocessing.get_context('fork')

    with fork.Pool(WORKERS) as pool:
        codes = set().union(*pool.imap_unordered(_codes, [(p, titles) for p in paths], chunksize=16))
    codes = sorted(c for c in codes if real(c, titles))
    with fork.Pool(WORKERS) as pool:
        data = {c: d for c, d in pool.imap_unordered(connectors, codes, chunksize=16) if d}
    table = {c: {k: dict(at=np.array([r['at'] for r in d[k]], float), axis=np.array([r['axis'] for r in d[k]], float))
                 for k in ('studs', 'sockets') if d[k]} for c, d in data.items()}
    with fork.Pool(WORKERS) as pool:
        found = [r for r in pool.imap_unordered(evidence, [(p, titles, table) for p in paths], chunksize=8) if r]

    models, seated, below, above, poses = Counter(), Counter(), defaultdict(Counter), defaultdict(Counter), Counter()
    building_sets, building_uses = Counter(), Counter()
    for name, uses, seats, under, over, posed in found:
        models.update(uses.keys())
        seated.update(seats)
        poses.update(posed)
        for (rider, support), n in under.items():
            below[rider][support] += n
            above[support][rider] += n
        if name.removesuffix('-1') in BUILDINGS:
            building_sets.update(uses.keys())
            building_uses.update(uses)

    ranked = sorted((c for c in data if building_sets[c] and not titles[c].startswith('Technic ')),
                    key=lambda c: (-building_sets[c] - min(building_uses[c], 400) / 1000, c))
    kits = choose_kits(poses, set(ranked[:SHELF]), titles)
    shelf = {}
    for code in ranked[:SHELF]:
        d = data[code]
        size = [round(b - a, 1) for a, b in zip(*(d['body'] or d['bounds']).values())] if d['body'] or d['bounds'] else None
        entry = dict(title=titles[code], job=job(titles[code], {r['face'] for r in d['studs']}), sets=building_sets[code],
                     seat='kit' if code in kits else 'on' if seated[code] >= PROVEN else 'at', size=size)
        for kind in ('studs', 'sockets'):
            faces = Counter(r['face'] for r in d[kind])
            if faces:
                entry[kind] = dict(faces)
        for name, partners in (('sits_on', below), ('carries', above)):
            top = [c for c, _ in partners[code].most_common(12) if real(c, titles)][:3]
            if top:
                entry[name] = top
        if traits(d):
            entry['does'] = traits(d)
        if entry['seat'] == 'kit':
            entry['kit'] = kits[code]
        shelf[code] = entry
    reserve = {c: traits(data[c]) for c in sorted(data)
               if c not in shelf and models[c] >= RESERVE_MODELS and seated[c] >= PROVEN}
    result = dict(note='Written by scripts/parts_shelf.py; read by search parts. Sizes are body LDU. '
                       'seat: on = place with on; kit = place in its frame at the recorded pose; at = no stud holds it.',
                  models=len(found), shelf=shelf, reserve=reserve, fragments=fragments, moved=moved)
    lines = json.dumps(result, ensure_ascii=False, separators=(',', ':')).replace('},"', '},\n"').replace('],"', '],"')
    atomic_write(OUTPUT, lines + '\n')
    print(f'{len(found)} of {len(paths)} models; shelf {len(shelf)} {dict(Counter(e["seat"] for e in shelf.values()))}; '
          f'reserve {len(reserve)}; {OUTPUT.stat().st_size / 1000:.0f} kB')
    print(dict(Counter(e['job'] for e in shelf.values())))
    if args.gaps:
        gaps = [c for c in data if models[c] >= RESERVE_MODELS and seated[c] < PROVEN and not data[c]['technic']]
        for code in sorted(gaps, key=lambda c: -models[c]):
            print(f'{code}\t{models[code]} models\t{", ".join(data[code]["other"]) or "no connector data"}\t{titles[code]}')


def _codes(job):
    path, titles = job
    try:
        return {r[0] for r in placements(path, titles)}
    except Exception:
        return set()


if __name__ == '__main__':
    main()
