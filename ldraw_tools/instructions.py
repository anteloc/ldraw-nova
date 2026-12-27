"""The building manual of a finished model: a vector PDF that shows its building steps, in the way of buildinginstructions.js.

The steps are those of the MPD, which `finalize` puts in an order that a person can follow. A submodel is built right before
the step that places it. x2cad draws the pictures (data/instructions/draw.py); this module puts them on pages.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import json
import math
import os
from pathlib import Path, PurePosixPath
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
import pymupdf

from . import buildability
from .building_order import Document
from .common import DATA, normalized, tool_path
from .schematics import header

PAGE = 297, 210  # mm
EDGE, GAP, FOOTER = 6, 4, 7  # mm
# A step takes a quarter, a half or all of a page, by the number of parts in its picture.
QUARTER, HALF = 45, 200
MANY = 12  # Different parts in one step, from which it takes a page to show them
LEVELS = 'FFFFFF', 'FFFF88', 'CCFFCC', 'FFBB99', '99AAFF', 'FF99FF', 'D9FF99', 'FFC299'  # Those of buildinginstructions.js
MAGENTA = 'FF00FF'  # Marks misplaced parts, as in the schematics
LEGEND = 'MISPLACED PART, SHOWN THROUGH THE PARTS IN FRONT OF IT'
PROCESSES = min(6, os.cpu_count() or 1)
SECONDS_PER_PART = 0.04  # To draw one part in one picture; measured at 0.025 to 0.033
SECONDS_AT_LEAST = 5
POINT = 72 / 25.4  # In one mm


@dataclass
class Step:
    section: str  # Which submodel, in which colours
    title: str
    level: int  # How deep in the model
    copies: int  # How many of the submodel are needed
    start: int  # The parts of the submodel before this step,
    end: int  # and after it
    adds: list  # ((number, colour) or a submodel, how many, the steps that showed how to build it or None)
    place: tuple  # (step of the submodel, its steps)
    slot: tuple = ()  # (page, rectangle in mm)

    @property
    def quarters(self):
        """How much of a page it needs, in quarters."""
        return 4 if self.end > HALF or len(self.adds) > MANY else 1 if self.end <= QUARTER else 2


class Manual:
    """The steps of a model in reading order, and the parts of each submodel in the order of the file."""

    def __init__(self, text, marks=None):
        self.document, self.marks = Document.read(text), marks or {}
        self.parts, self.wrong, self.steps, self.shown, self.known = {}, {}, [], {}, {}
        self.root = self.build(self.document.root, '16', 0, 1)

    def flat(self, name, colour):
        """[number, colour, x, y, z, a..i] of every part of a submodel, in the order of the file."""
        if (name, colour) not in self.known:
            self.known[name, colour] = [row for thing in self.document.sections[name].things for row in self.placed(thing, colour)]
        return self.known[name, colour]

    def placed(self, thing, colour):
        colour = colour if thing.colour == '16' else thing.colour
        if not self.document.child(thing):
            return [[normalized(thing.reference).removesuffix('.dat'), int(colour, 0), *thing.position.tolist(), *thing.matrix.ravel().tolist()]]
        return [[number, code, *(thing.position + thing.matrix @ row[:3]).tolist(), *(thing.matrix @ np.reshape(row[3:], (3, 3))).ravel().tolist()]
                for number, code, *row in self.flat(normalized(thing.reference), colour)]

    def key(self, name, colour):
        """What tells apart two submodels to build: the same one in another colour is another one."""
        rows = self.flat(name, colour)
        same = [key for key, parts in self.parts.items() if key.rsplit('|', 1)[0] == name and [r[:2] for r in parts] == [r[:2] for r in rows]]
        key = same[0] if same else f'{name}|{colour}'
        self.parts.setdefault(key, rows)
        self.wrong[key] = sorted(self.marks.get('' if name == self.document.root else name, []))
        return key

    def build(self, name, colour, level, copies):
        """Add the steps of a submodel, after those of the submodels it needs; its key."""
        key, section = self.key(name, colour), self.document.sections[name]
        title, own, first = PurePosixPath(section.name.replace('\\', '/')).stem, [], len(self.steps) + 1
        end = 0
        for things in section.steps:
            counts, seen, start = Counter(), {}, end
            for thing in things:
                paint = colour if thing.colour == '16' else thing.colour
                placed = self.placed(thing, colour)
                child = self.document.child(thing) if len(placed) > 1 else None  # One part needs no steps of its own
                counts[self.key(normalized(thing.reference), paint) if child
                       else tuple(placed[0][:2])] += 1
                end += len(placed)
            for what, count in counts.items():
                if isinstance(what, str):
                    seen[what] = self.shown.get(what)
                    if not seen[what]:
                        child, paint = what.rsplit('|', 1)
                        self.build(child, paint, level + 1, copies * count)
            step = Step(key, title, level, copies, start, end, [(what, count, seen.get(what)) for what, count in counts.items()], ())
            own.append(step)
            self.steps.append(step)
        for number, step in enumerate(own, 1):
            step.place = number, len(own)
        self.shown[key] = first, len(self.steps)
        return key

    def drawn(self):
        """The parts in all pictures together, and in the largest one."""
        ends = [step.end for step in self.steps] + [len(parts) for parts in self.parts.values()] + [len(self.parts[self.root])]
        return sum(ends), max(ends)


def estimate(text):
    """How long the manual of a model takes to make, in words."""
    total, largest = Manual(text).drawn()
    seconds = SECONDS_AT_LEAST + SECONDS_PER_PART * max(total / PROCESSES, largest)
    minutes = math.ceil(seconds / 60)
    return 'less than a minute' if seconds < 50 else 'about a minute' if minutes == 1 else f'about {minutes} minutes'


def lay_out(steps, first_page):
    """Give every step a place, down the columns of the pages, and return the number of the next page."""
    width, height = (PAGE[0] - 2 * EDGE - GAP) / 2, PAGE[1] - 2 * EDGE - FOOTER
    halves = []  # Two for each page; each holds one or two steps
    for step in steps:
        if step.quarters == 4:
            halves += [[]] * (len(halves) % 2) + [[step], [step]]
        elif step.quarters == 1 and halves and [other.quarters for other in halves[-1]] == [1]:
            halves[-1].append(step)
        else:
            halves.append([step])
    for k, half in enumerate(halves):
        alone = k % 2 == 0 and (k + 1 == len(halves) or not halves[k + 1])  # Nothing beside it: it takes the page
        for row, step in enumerate(half):
            if step.quarters == 4 and k % 2:
                continue  # Its other half
            tall = (height - GAP) / 2 if len(half) == 2 else height
            step.slot = first_page + k // 2, (EDGE + (k % 2) * (width + GAP), EDGE + row * (tall + GAP),
                                              2 * width + GAP if alone or step.quarters == 4 else width, tall)
    return first_page + (len(halves) + 1) // 2


def areas(slot):
    """((x, y, width, height) of the parts list, and of the picture): side by side in a wide slot, or one below the other."""
    x, y, width, height = slot
    if width > height:
        side = min(0.3 * width, 62)
        return (x + 2, y + 13, side - 2, height - 15), (x + side + 2, y + 4, width - side - 4, height - 10)
    top = 0.22 * height
    return (x + 16, y + 2, width - 18, top - 2), (x + 2, y + top + 6, width - 4, height - top - 12)


def colour(code):
    return tuple(int(code[i:i + 2], 16) / 255 for i in (0, 2, 4))


def rectangle(x, y, width, height):
    return pymupdf.Rect(x, y, x + width, y + height) * POINT


class Pages:
    """The PDF under construction, in millimetres from the top left corner."""

    def __init__(self, folder):
        self.pdf, self.folder, self.pictures = pymupdf.open(), folder, {}
        self.bold, self.plain = pymupdf.Font('hebo'), pymupdf.Font('helv')

    def page(self, number):
        while len(self.pdf) < number:
            self.pdf.new_page(width=PAGE[0] * POINT, height=PAGE[1] * POINT)
        return self.pdf[number - 1]

    def box(self, number, area, fill=None, line=None, width=0.25, radius=None):
        self.page(number).draw_rect(rectangle(*area), color=line and colour(line), fill=fill and colour(fill), width=width * POINT,
                                    radius=radius and radius / min(area[2:]))

    def text(self, number, x, y, text, size, *, bold=False, align=0, shade='000000', widest=None):
        """One line; `size` is its height in mm, `y` its baseline, `align` 0, 0.5 or 1. Shrinks, then is cut, to `widest`."""
        text = text.encode('latin-1', 'replace').decode('latin-1')
        font, points = self.bold if bold else self.plain, size * POINT / 0.72
        if widest and font.text_length(text, points) > widest * POINT:
            points = max(0.75 * points, points * widest * POINT / font.text_length(text, points))
            while len(text) > 1 and font.text_length(text, points) > widest * POINT:
                text = text[:-1]
        width = font.text_length(text, points)
        self.page(number).insert_text((x * POINT - align * width, y * POINT), text, fontsize=points,
                                      fontname='hebo' if bold else 'helv', color=colour(shade))
        return width / POINT

    def picture(self, name):
        if name not in self.pictures:
            self.pictures[name] = pymupdf.open(self.folder / f'{name}.pdf')
        return self.pictures[name]

    def size(self, name):
        box = self.picture(name)[0].rect
        return box.width / POINT, box.height / POINT

    def place(self, number, name, area):
        self.page(number).show_pdf_page(rectangle(*area), self.picture(name))


def spread(items, width, height, note):
    """Places for a parts list: (picture size, [(x, y) of each item]) at the largest scale at which it fits.

    Each item is (width, height, lines of text below it). `note` is the height of such a line.
    """
    for scale in [0.92 ** k for k in range(60)]:
        x = y = row = 0
        places = []
        for wide, tall, lines in items:
            wide, tall = max(wide * scale, 3.2 * note), tall * scale + (1 + lines) * note + 2
            if x and x + wide > width:
                x, y, row = 0, y + row, 0
            places.append((x, y))
            x, row = x + wide + 2.5, max(row, tall)
        if y + row <= height and all(w * scale <= width for w, _, _ in items):
            break
    return scale, places


class Writer(Pages):
    """Draws the pages of one manual, from the pictures in a folder."""

    def __init__(self, folder, manual, names, looks):
        super().__init__(folder)
        self.manual, self.names, self.marked, last, self.turns = manual, names, set(), {}, set()
        for index, (step, look) in enumerate(zip(manual.steps, looks)):
            if last.setdefault(step.section, look) != look:
                self.turns.add(index)  # Seen from another side than in the step before of the same submodel
            last[step.section] = look

    def parts_list(self, step, area):
        """The parts and submodels that a step adds."""
        number, (x, y, width, height) = step.slot[0], area
        section, note = self.manual.parts[step.section], 3.4
        wrong = {tuple(section[i][:2]) for i in self.manual.wrong[step.section] if step.start <= i < step.end}
        adds = [(self.names[what], count, built, what in wrong) for what, count, built in step.adds]
        adds.sort(key=lambda add: (add[2] is not None, self.size(add[0])[0]))
        scale, places = spread([(*self.size(name), 0 if built is None else 1) for name, _, built, _ in adds], width - 4, height - 3, note)
        used = max(py + self.size(name)[1] * scale + (1 + (built is not None)) * note for (_, py), (name, _, built, _) in zip(places, adds))
        across = max(px + max(self.size(name)[0] * scale, 3.2 * note) for (px, _), (name, *_) in zip(places, adds))
        self.box(number, (x, y, min(width, across + 4), min(height, used + 4)), fill='FFFFFF', line='808080', radius=1.5)
        for (px, py), (name, count, built, misplaced) in zip(places, adds):
            wide, tall = (scale * side for side in self.size(name))
            left, top = x + 2 + px, y + 1.5 + py
            self.place(number, name, (left, top, wide, tall))
            if misplaced:
                self.box(number, (left - 0.6, top - 0.6, wide + 1.2, tall + 1.2), line=MAGENTA, width=0.6)
            self.text(number, left, top + tall + note, f'{count}x', 2.6, bold=True)
            if built:
                first, last = built
                self.text(number, left, top + tall + 2 * note, f'as in step{"s" * (last > first)} {first}' + f'-{last}' * (last > first), 1.9)

    def turned(self, number, x, y):
        """The sign that the model is seen from another side than before: two arrows in a circle."""
        shape, r = self.page(number).new_shape(), 3.6
        for start in 20, 200:
            arc = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(start, start + 131, 10)]
            shape.draw_polyline([pymupdf.Point(*point) * POINT for point in arc])
            shape.finish(color=(0, 0, 0), width=0.7 * POINT, closePath=False)
            (px, py), angle = arc[-1], math.radians(start + 130 + 98)
            tip = [(px + a * math.cos(angle) - c * math.sin(angle), py + a * math.sin(angle) + c * math.cos(angle))
                   for a, c in ((1.9, 0), (-0.4, 1.5), (-0.4, -1.5))]
            shape.draw_polyline([pymupdf.Point(*point) * POINT for point in tip])
            shape.finish(fill=(0, 0, 0), color=None)
        shape.commit()

    def step(self, index):
        step = self.manual.steps[index]
        number, slot = step.slot
        x, y, width, height = slot
        listed, drawn = areas(slot)
        self.box(number, slot, fill=LEVELS[step.level % len(LEVELS)], line='B0B0B0', radius=2)
        self.place(number, f'step-{index}', drawn)
        self.parts_list(step, listed)
        self.text(number, x + 3, y + 10, str(index + 1), 7, bold=True, widest=None if width > height else 14)
        self.text(number, x + width - 3, y + height - 2, f'{step.title}, step {step.place[0]} of {step.place[1]}', 1.9, align=1, shade='505050',
                  widest=0.6 * width)
        if step.copies > 1:
            self.text(number, x + width - 4, y + height - 6, f'x{step.copies}', 9, bold=True, align=1)
        if index in self.turns:
            self.turned(number, x + width - 8, drawn[1] + 4)
        if any(i < step.end for i in self.manual.wrong[step.section]):
            self.marked.add(number)

    def cover(self, title, author, model, measured):
        name, size = 'icon-cover', self.size('icon-cover')
        scale = min(1, 150 / size[0], 172 / size[1])
        wide, tall = size[0] * scale, size[1] * scale
        self.place(1, name, (208 - wide / 2, 105 - tall / 2, wide, tall))
        words, lines = title.split(), ['']
        for word in words:
            longer = f'{lines[-1]} {word}'.strip()
            lines = [*lines[:-1], longer] if self.bold.text_length(longer, 8 * POINT / 0.72) <= 108 * POINT or not lines[-1] else [*lines, word]
        for k, line in enumerate(lines):
            self.text(1, 14, 40 + 11 * k, line, 8, bold=True, widest=108)
        y = 40 + 11 * len(lines)
        self.text(1, 14, y, 'Building manual', 4.5)
        parts = self.manual.parts[self.manual.root]
        found = buildability.summary(measured) if measured else 'not checked'
        for label, value in (('Parts', f'{len(parts):,}'), ('Steps', f'{len(self.manual.steps):,}'),
                             ('Estimated buildability', found.split(', ')[0].split(' in ')[0]),
                             ('Estimated misplaced parts', found.split('parts: ')[-1]),
                             ('Model', model.name), ('Author', author), ('Part data', 'LDraw, CC BY 4.0')):
            y += 11
            self.text(1, 14, y, label, 2.2, shade='606060')
            self.text(1, 14, y + 4.5, value, 3, widest=100)
        if self.manual.wrong[self.manual.root]:
            self.marked.add(1)

    def inventory(self, number, describe, paint):
        """All parts of the model, from page `number` on."""
        counts = Counter(tuple(row[:2]) for row in self.manual.parts[self.manual.root])
        columns, rows, top = 6, 5, 20
        wide, tall = (PAGE[0] - 2 * EDGE) / columns, (PAGE[1] - top - FOOTER - EDGE) / rows
        listed = sorted(counts, key=lambda part: (describe(part[0]), part[1]))
        for k, part in enumerate(listed):
            page, cell = number + k // (columns * rows), k % (columns * rows)
            if not cell:
                self.text(page, EDGE + 2, 14, 'Parts list' + ', continued' * (k > 0), 5, bold=True)
            x, y = EDGE + cell % columns * wide, top + cell // columns * tall
            self.box(page, (x + 1, y + 1, wide - 2, tall - 2), line='C0C0C0', radius=1.5)
            size = self.size(self.names[part])
            scale = min(1, (wide - 6) / size[0], (tall - 15) / size[1])
            self.place(page, self.names[part], (x + (wide - size[0] * scale) / 2, y + 2, size[0] * scale, size[1] * scale))
            self.text(page, x + 3, y + tall - 9, f'{counts[part]}x', 3.2, bold=True)
            self.text(page, x + wide - 3, y + tall - 9, part[0], 2.2, align=1)
            self.text(page, x + 3, y + tall - 5.6, describe(part[0]), 1.9, widest=wide - 6)
            self.text(page, x + 3, y + tall - 2.6, paint(part[1]), 1.9, widest=wide - 6)

    def footers(self, title):
        for number in range(1, len(self.pdf) + 1):
            if number > 1:
                self.text(number, PAGE[0] - EDGE, PAGE[1] - 5, str(number), 3, align=1)
                self.text(number, EDGE, PAGE[1] - 5, title, 2.2, shade='606060', widest=120)
            if number in self.marked:
                self.box(number, (PAGE[0] / 2 - 10, PAGE[1] - 8, 3.5, 3.5), fill=MAGENTA, line='000000', width=0.1)
                self.text(number, PAGE[0] / 2 - 5, PAGE[1] - 5.2, LEGEND, 1.9)

    def bookmarks(self):
        """The cover, every submodel at its first step, and the parts list."""
        rows, level = [[1, 'Cover', 1]], 1
        for step in self.manual.steps:
            if step.place[0] == 1:
                rows.append([step.level + 1, step.title, step.slot[0]])
        # The model itself starts after the submodels of its first step, but a deeper bookmark cannot come first.
        for row in rows:
            row[0] = level = min(row[0], level + 1)
        return rows


def describe(number, parts):
    """The name of a part; that of its new number if it has moved."""
    name = parts.by_code.get(number) or 'Part made for this model'
    return describe(name.removeprefix('~Moved to ').strip(), parts) if name.startswith('~Moved to ') else name


def pictures(manual, model, folder):
    """Draw everything into the folder; (name of the picture of each part and submodel, the view of each step)."""
    tool = tool_path('x2cad')
    if not tool:
        raise ValueError('x2cad is missing. Install it with ./setup.sh.')
    ids = {key: str(k) for k, key in enumerate(manual.parts)}
    names, icons = {}, {}
    for step in manual.steps:
        for what, _, _ in step.adds:
            if what not in names:
                name = str(len(names))
                names[what] = f'icon-{name}'
                icons[name] = dict(section=ids[what], size=(50, 45)) if isinstance(what, str) else dict(part=what, size=(70, 60))
    icons['cover'] = dict(section=ids[manual.root], size=(150, 172), scale=2)
    jobs = dict(model=str(model), processes=PROCESSES, icons=icons,
                sections={ids[key]: dict(parts=parts, wrong=manual.wrong[key]) for key, parts in manual.parts.items()},
                steps=[dict(section=ids[step.section], start=step.start, end=step.end, size=areas(step.slot[1])[1][2:]) for step in manual.steps])
    (folder / 'jobs.json').write_text(json.dumps(jobs))
    return names, [str(Path(tool).resolve().parent / 'python'), str(DATA / 'instructions/draw.py'), str(folder / 'jobs.json'), str(folder)]


def instructions(model, library, parts, *, timeout=3600):
    """Make ai-NAME-instructions.pdf beside a finished model; (report, exit status)."""
    from .deliver import final_review, manual_path, manual_row
    model = Path(os.path.abspath(Path(model).expanduser()))
    if not model.is_file():
        raise ValueError(f'No model {model}')
    measured, problem = final_review(model)
    text = model.read_text(encoding='utf-8-sig')
    manual = Manual(text, (measured or {}).get('marks'))
    title, author, _ = header(model)
    after = lay_out(manual.steps, 2)
    target = manual_path(model)
    with TemporaryDirectory(prefix='.instructions-', dir=model.parent) as temp:
        folder = Path(temp)
        names, command = pictures(manual, model, folder)
        env = dict(os.environ, LDRAWDIR=str(library), PYTHONDONTWRITEBYTECODE='1')
        result = subprocess.run(command, env=env, capture_output=True, text=True, timeout=timeout)
        if result.returncode:
            raise ValueError(f'The pictures could not be drawn: {result.stderr.strip()[-600:]}')
        writer = Writer(folder, manual, names, json.loads((folder / 'looks.json').read_text()))
        writer.cover(title, author, model, measured)
        for index in range(len(manual.steps)):
            writer.step(index)
        paint = lambda code: (parts.colours_by_code[code].name.replace('_', ' ') if code in parts.colours_by_code else f'Colour {code:#x}')
        writer.inventory(after, lambda number: describe(number, parts), paint)
        writer.footers(title)
        writer.pdf.set_metadata(dict(title=f'{title}: building manual', author=author))
        writer.pdf.set_toc([*writer.bookmarks(), [1, 'Parts list', after]])
        made = folder / target.name
        writer.pdf.save(made, garbage=3, deflate=True)
        pages = len(writer.pdf)
        writer.pdf.close()
        made.replace(target)
    return dict(checks_passed=True, card=manual_row(model), output=str(target), pages=pages, steps=len(manual.steps),
                problems=[problem] if problem else []), 0
