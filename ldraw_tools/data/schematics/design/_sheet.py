"""How the sheets of a design are drawn. The design itself is in design.py; nothing needs a change here.

Points are LDU in the coordinates of the plan: x to the right, y down (so up is negative), z to the back.
A panel seen from the front or back takes (x, y), from a side (z, y), from the top (x, z).
"""
import math
from collections import defaultdict
from dataclasses import dataclass
from itertools import pairwise
from textwrap import wrap

from x2cad import Plot, bricks as b, drafting as d
from x2cad.errors import ConversionError

STUD, BRICK, PLATE = b.STUD, b.BRICK, b.PLATE  # 20, 24 and 8 LDU
SCALES = 2, 1, 1 / 1.5, 1 / 2, 1 / 2.5, 1 / 3, 1 / 4, 1 / 5, 1 / 6, 1 / 8, 1 / 10, 1 / 15, 1 / 20, 1 / 30
TEXTS = "room", "label"
LINES = {"axis": "center", "hidden": "hidden", "phantom": "phantom", "thin": "solid"}  # Open lines, not areas
TITLE, CHARACTER = 3.5, 0.7  # Height of panel titles in mm, and the width of a letter for its height


@dataclass
class Panel:
    """One view of the design: its shapes from back to front, as (name, colour, points) or (..., note).

    A colour is a name in PALETTE; "cut" for hatched material in a floor plan or section; "axis", "hidden",
    "phantom" or "thin" for an open line; "room" for a name and size, written in the middle or, clear of
    furniture, at a fourth entry (across, up); "label" for a name written at its one point.
    Shapes named "" are left out of the feature table. `across` and `up` are the places to dimension.
    """

    look: str  # front, back, left, right or top
    shapes: list
    across: tuple = ()  # Studs
    up: tuple = ()  # Bricks up, or studs to the back in a floor plan
    cut: float | None = None  # A floor plan or section: the LDU coordinate at which it cuts the model
    unit: float = BRICK  # Height of one step of `up`; STUD for Technic, whose holes are 20 apart

    @property
    def step(self):
        return STUD if self.look == "top" else self.unit

    @property
    def sign(self):
        return 1 if self.look == "top" else -1


# Shapes


def box(x0, up0, x1, up1, unit=BRICK):
    """A rectangle in an elevation: studs across, bricks up."""
    return [(STUD * x, -unit * u) for x, u in ((x0, up0), (x1, up0), (x1, up1), (x0, up1))]


def area(x0, z0, x1, z1):
    """A rectangle in a floor plan or a top view: studs."""
    return [(STUD * x, STUD * z) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))]


def arc(center, radius, start=0, sweep=360):
    """Points of an arc in LDU; degrees counterclockwise from the right, as seen in an elevation."""
    count = max(2, math.ceil(abs(sweep) / 6))
    angles = [math.radians(start + sweep * i / count) for i in range(count + 1)]
    return [(center[0] + radius * math.cos(a), center[1] - radius * math.sin(a)) for a in angles]


def curve(*points, steps=8):
    """A smooth line through LDU points that never bulges beyond them. Repeat a point to make a corner there."""
    slope = lambda a, b, c: [2 * (q - p) * (r - q) / (r - p) if (q - p) * (r - q) > 0 else 0 for p, q, r in zip(a, b, c)]
    ends = [points[0], *points, points[-1]]
    line = [points[0]]
    for p0, p1, p2, p3 in zip(ends, ends[1:], ends[2:], ends[3:]):
        if p1 == p2:
            continue
        m1, m2 = slope(p0, p1, p2), slope(p1, p2, p3)
        for t in (i / steps for i in range(1, steps + 1)):
            h = 2 * t**3 - 3 * t**2 + 1, t**3 - 2 * t**2 + t, 3 * t**2 - 2 * t**3, t**3 - t**2
            line.append(tuple(h[0] * a + h[1] * m + h[2] * c + h[3] * n for a, m, c, n in zip(p1, m1, p2, m2)))
    return line


def move(points, across=0, down=0):
    """The same outline elsewhere, in LDU."""
    return [(x + across, y + down) for x, y in points]


def mirror(points, about=0):
    """The other half of a symmetrical outline: `points + mirror(points)` closes it."""
    return [(2 * about - x, y) for x, y in reversed(points)]


# Sheets


def _solid(shapes):
    return [s for s in shapes if s[1] not in LINES and s[1] not in TEXTS]


def _bounds(points):
    xs, ys = zip(*points)
    return min(xs), min(ys), max(xs), max(ys)


def _number(value):
    return f"{round(value, 2) + 0.0:.2f}".rstrip("0").rstrip(".")


def _box(panel, model):
    """What a panel shows, in whole steps of its grid: (across, up) from low to high."""
    points = [p for shape in panel.shapes for p in shape[2]]
    if model:
        low, high = b.bounds(model)
        axes = {"top": (0, 2), "front": (0, 1), "back": (0, 1)}.get(panel.look, (2, 1))
        points += [tuple(corner[k] for k in axes) for corner in (low, high)]
    x0, y0, x1, y1 = _bounds(points)
    ups = sorted(panel.sign * y / panel.step for y in (y0, y1))
    return math.floor(x0 / STUD + 1e-6), math.floor(ups[0] + 1e-6), math.ceil(x1 / STUD - 1e-6), math.ceil(ups[1] - 1e-6)


def _layout(boxes, width, height, together=1):
    """The largest scale at which the panels fit in rows, and the lower left corner of each. So many stay `together`."""
    for scale in SCALES:
        sizes = [(max((x1 - x0) * STUD * b.LDU * scale + 28, TITLE * CHARACTER * (len(name) + 8) + 12),
                  (u1 - u0) * step * b.LDU * scale + 28) for name, (x0, u0, x1, u1), step in boxes]
        rows, room = [[]], width
        groups = [range(i, i + together) for i in range(0, len(sizes), together)]
        wide = [sum(sizes[i][0] for i in group) for group in groups]
        for group, w in zip(groups, wide):
            if w > room and rows[-1]:
                rows.append([])
                room = width
            rows[-1] += group
            room -= w
        fits = max(wide) <= width
        if fits and sum(max(sizes[i][1] for i in row) for row in rows) <= height:
            places, top = {}, height
            for row in rows:
                top -= max(sizes[i][1] for i in row)
                left, gap = 0, (width - sum(sizes[i][0] for i in row)) / (len(row) + 1)
                for i in row:
                    left += gap
                    places[i] = left, top
                    left += sizes[i][0]
            return scale, places
    raise ValueError("The design is too large for one sheet: draw fewer panels on it")


def _grid(view, panel, box):
    """Pale lines, numbered in studs across and in bricks, or studs, up."""
    plot, (x0, u0, x1, u1) = view.plot, box
    point = lambda x, u: view((STUD * x, panel.sign * panel.step * u))
    for start, end, step, line, write in (
            (x0, x1, STUD, lambda n: (point(n, u0), point(n, u1)), ("top", 0, -1.5)),
            (u0, u1, panel.step, lambda n: (point(x0, n), point(x1, n)), ("right", -1.5, 0))):
        cell = view.length(step)
        every = next(n for n in (1, 2, 4, 8, 16, 32) if cell * n >= 1.4)
        label = next(n for n in (1, 2, 4, 8, 16, 32, 64) if cell * n >= (6 if step is STUD else 3.6))
        for n in range(start, end + 1):
            if n % every == 0:
                plot.pen(90, color=(195, 195, 195), width=0.13)
                plot.line(*line(n))
            if n % label == 0:
                anchor, dx, dy = write
                at = min(line(n)) if anchor == "right" else min(line(n), key=lambda p: p[1])
                plot.pen(d.THIN)
                plot.text((at[0] + dx, at[1] + dy), str(n), size=1.8, anchor=anchor)


def _label(plot, spot, *lines):
    """Lines of text on a white ground, in the middle of a spot."""
    x, y, step = *spot, 2.8
    width, height = CHARACTER * 1.8 * max(map(len, lines)) + 2, step * len(lines)  # x2cad overlooks a tighter ground
    plot.fill_style("solid")
    plot.pen(91, color="white", width=0.1)
    plot.rect((x - width / 2, y - height / 2), (width, height), fill=True, outline=False)
    plot.pen(d.THIN)
    for i, line in enumerate(lines):
        plot.text((x, y + height / 2 - step * (i + 0.5)), line, size=1.8, anchor="center")


def _draw(view, panel, palette):
    plot = view.plot
    for name, colour, points, *_ in panel.shapes:
        spots = [view(p) for p in points]
        if colour in TEXTS:
            continue
        if colour in LINES:
            plot.pen(d.THIN)
            plot.line_type(LINES[colour])
            plot.line(*spots)
            plot.line_type()
            continue
        if colour == "cut":
            plot.pen(d.THIN)
            plot.fill_style("hatch", spacing=0.8, angle=45)
        elif colour in palette:
            plot.fill_style("solid")
            plot.pen(20 + list(palette).index(colour), color=palette[colour], width=0.1)
        else:
            raise ValueError(f"{name or 'A shape'} has the colour {colour!r}, which is not in PALETTE")
        plot.polygon(spots, fill=True, outline=False)
        plot.pen(d.THICK if colour == "cut" else d.THIN)
        plot.polygon(spots)
    for name, colour, points, *at in panel.shapes:
        if colour in TEXTS:
            x0, y0, x1, y1 = _bounds(points)
            spot = (at[0][0] * STUD, panel.sign * at[0][1] * panel.step) if at else ((x0 + x1) / 2, (y0 + y1) / 2)
            size = f"{_number((x1 - x0) / STUD)} X {_number((y1 - y0) / panel.step)}"
            _label(plot, view(spot), name, *([size] if colour == "room" else []))


def _chain(plot, spots, values, offset, vertical=False):
    """Dimensions on one line with ticks. A number too wide for its gap goes to the far side of the line."""
    size, away = 2.5, math.copysign(1, offset)
    sheet = (lambda along, off: (spots[0][0] + off, along)) if vertical else (lambda along, off: (along, spots[0][1] + off))
    marks = [spot[vertical] for spot in spots]
    plot.pen(d.THIN)
    plot.line(sheet(marks[0], offset), sheet(marks[-1], offset))
    for mark in marks:
        plot.line(sheet(mark, away * 0.8), sheet(mark, offset + away * 0.8))
        (x, y) = sheet(mark, offset)
        plot.line((x - 0.8, y - 0.8), (x + 0.8, y + 0.8))
    free, end = min(marks) + 0.5, max(marks) - 0.5  # Where the far side is free
    for low, high, value in sorted((*sorted(pair), value) for pair, value in zip(pairwise(marks), values)):
        width, middle = CHARACTER * size * len(value), (low + high) / 2
        near = width <= high - low
        if not near:
            middle = max(min(middle, end - width / 2), free + width / 2)
            free = middle + width / 2 + 0.8
        side = -away if near else away  # Up or, for a vertical line, to the right
        plot.text(sheet(middle, offset + 1.1 * side), value, size=size, angle=90 if vertical else 0,
                  anchor="bottom" if (side < 0) == vertical else "top")


def _dimensions(view, panel, box):
    x0, u0, x1, u1 = box
    at = lambda x, u: view((STUD * x, panel.sign * panel.step * u))
    low = u0 - 3.4 / view.length(panel.step)  # Clear of the numbers of the grid
    right = max(x0, x1, key=lambda x: at(x, u0)[0])
    for places, spot, offset, vertical in ((panel.across, lambda x: at(x, low), -4, False), (panel.up, lambda u: at(right, u), 4, True)):
        places = sorted(set(places))
        rows = [places, [places[0], places[-1]]] if len(places) > 2 else [places] if len(places) == 2 else []
        for i, row in enumerate(rows):
            _chain(view.plot, [spot(p) for p in row], [_number(q - p) for p, q in pairwise(row)], offset * (1 + 2 * i), vertical)


def _sizes(panels):
    """Width, height and depth of a design in LDU, from its areas."""
    spans = defaultdict(list)
    for panel in panels.values():
        across, down = ("x", "z") if panel.look == "top" else ("x" if panel.look in ("front", "back") else "z", "y")
        for shape in _solid(panel.shapes):
            for p in shape[2]:
                spans[across].append(p[0])
                spans[down].append(p[1])
    return [max(spans[k]) - min(spans[k]) if spans[k] else 0 for k in "xyz"]


def _units(panels):
    up = {panel.unit for panel in panels.values() if panel.look != "top"}
    return {"GRID ACROSS": "STUDS", "GRID UP": "BRICKS, STUDS IN PLANS" if BRICK in up else "STUDS", "POSITIONS": "AS IN THE PLAN"}


def _finish(plot, frame, title, name, credit, notes):
    plot.comment("Title block", id="title-block")
    d.title_block(plot, frame, title, {"SHEET": name, **notes}, subtitle=credit or None)
    return plot


def sheet(title, name, panels, palette, *, credit="", model=None, mark=None, notes=None):
    """Panels side by side at the largest scale that fits. With a built model, each is drawn as designed and as built;
    `mark(view, cut)` then draws over what is built."""
    plot = Plot(420, 297)
    d.pens(plot, 0.3)
    frame = d.sheet(plot).frame
    units, sizes = _units(panels), _sizes(panels)
    if model:
        panels = {f"{key}, {word}": panel for key, panel in panels.items() for word in ("INITIAL DESIGN", "END RESULT")}
    boxes = {key: _box(panel, model) for key, panel in panels.items()}
    scale, places = _layout([(key, boxes[key], panel.step) for key, panel in panels.items()], 376, 226,
                            2 if model else 1)
    for i, (key, panel) in enumerate(panels.items()):
        plot.comment(key, id=f"panel-{i + 1}")
        x0, u0, x1, u1 = boxes[key]
        left, low = places[i][0] + 26 + 11, places[i][1] + 54 + 16
        view = b.View(plot, (0, 0), scale, panel.look)
        corners = [view((STUD * x, panel.sign * panel.step * u)) for x, u in ((x0, u0), (x1, u1))]
        view.origin = left - min(c[0] for c in corners), low - min(c[1] for c in corners)
        _grid(view, panel, boxes[key])
        if key.endswith(", END RESULT"):
            d.pens(plot, 0.18)
            if panel.cut is None:
                view.draw(model, fill=True)
            else:
                try:
                    view.section(model, panel.cut, studs=False)
                except ConversionError:
                    key += "  NOTHING BUILT HERE"
            if mark:
                mark(view, panel.cut)
            d.pens(plot, 0.3)
        else:
            _draw(view, panel, palette)
        if not model:
            _dimensions(view, panel, boxes[key])
        top = max(view((STUD * x0, panel.sign * panel.step * u))[1] for u in (u0, u1))
        plot.pen(d.THIN)
        plot.text((left, top + 2.5), f"{key}  {view.ratio}", size=TITLE)
    if model:
        wide, tall, deep = sizes
        units = {"COMPARES": "DESIGN VS END RESULT", "DESIGNED, STUDS": f"{_number(wide / STUD)} WIDE, {_number(deep / STUD)} DEEP",
                 "DESIGNED, HEIGHT": f"{_number(tall / BRICK)} BRICKS", **units}
    return _finish(plot, frame, title, name, credit, {**units, **(notes or {})})


def _rows(panels):
    """The named shapes, equal ones together: feature, panel, colour, across, up, note."""
    groups = defaultdict(list)
    for key, panel in panels.items():
        for name, colour, points, *note in panel.shapes:
            if not name or colour in LINES or colour == "label":
                continue
            note = [n for n in note if isinstance(n, str)]
            x0, y0, x1, y1 = _bounds(points)
            ups = " TO ".join(_number(u) for u in sorted(panel.sign * y / panel.step for y in (y0, y1)))
            groups[name, key, colour, ups, _number((x1 - x0) / STUD), " ".join(note)].append(x0 / STUD)
    for (name, key, colour, ups, wide, note), starts in groups.items():
        starts = sorted(set(starts))
        across = ", ".join(map(_number, starts)) + f" ({wide} WIDE)" if len(starts) > 1 else (
            f"{_number(starts[0])} TO {_number(starts[0] + float(wide))}")
        cells = [wrap(text.upper(), n) or [""] for text, n in
                 ((name, 27), (key, 18), ("" if colour in ("cut", "room") else colour, 18), (across, 21), (ups, 14), (note, 31))]
        for i in range(max(map(len, cells))):
            yield [c[i] if i < len(c) else "" for c in cells]


def feature_table(title, panels, palette, *, credit=""):
    """Every named shape with its position: studs across, and bricks up or, in floor plans, studs to the back."""
    rows = list(_rows(panels))
    each = max(44, math.ceil(len(rows) / 2))
    height = 72 + 4.9 * (each + 1)
    plot = Plot(420, height)
    d.pens(plot, 0.3)
    frame = d.sheet(plot).frame
    columns = [("FEATURE", 37), ("PANEL", 26), ("COLOUR", 26), ("ACROSS", 30), ("UP OR BACK", 21), ("NOTE", 42)]
    for i, start in enumerate(range(0, len(rows), each)):
        plot.comment(f"Features {i + 1}", id=f"features-{i + 1}")
        d.table(plot, (28 + 190 * i, height - 16), columns, rows[start:start + each], size=1.8, row=4.9)
    return _finish(plot, frame, title, "FEATURES", credit, _units(panels))
