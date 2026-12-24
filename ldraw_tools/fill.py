"""The ``fill`` placement: close the gaps that no other technique covers with plain parts and staggered seams.

A fill is a set of cells, one stud wide and deep and one layer high. Each layer is laid in strips and
cut into standard parts. Of several ways to lay it, the best one has few parts, no seam above a seam
of the layer below and no part over a hole without support. Corners and floor layers cross as a result.
"""
from __future__ import annotations

from functools import lru_cache
from itertools import groupby, islice
import json

import numpy as np

STUD = 20
# height of a layer in LDU, widest strip, parts by (short side, long side) in studs. All have their long
# side along X and their origin at the top centre.
MATERIALS = {
    'bricks': (24, 2, {(1, 1): '3005', (1, 2): '3004', (1, 3): '3622', (1, 4): '3010', (1, 6): '3009', (1, 8): '3008',
                       (2, 2): '3003', (2, 3): '3002', (2, 4): '3001', (2, 6): '2456', (2, 8): '3007'}),
    'plates': (8, 4, {(1, 1): '3024', (1, 2): '3023b', (1, 3): '3623', (1, 4): '3710', (1, 6): '3666', (1, 8): '3460',
                      (1, 10): '4477', (2, 2): '3022', (2, 3): '3021', (2, 4): '3020', (2, 6): '3795', (2, 8): '3034',
                      (2, 10): '3832', (2, 12): '2445', (4, 4): '3031', (4, 6): '3032', (4, 8): '3035',
                      (4, 10): '3030', (4, 12): '3029'}),
    'tiles': (8, 2, {(1, 1): '3070b', (1, 2): '3069b', (1, 3): '63864', (1, 4): '2431', (1, 6): '6636', (1, 8): '4162',
                     (2, 2): '3068b', (2, 3): '26603', (2, 4): '87079', (2, 6): '69729'}),
}
# What a fault costs, in parts: a stud of seam above a seam, a seam over a hole, a part with nothing below it, a 1 x 1
# and every group of parts that the studs leave separate.
SEAM, OVER_HOLE, UNHELD, SINGLE, LOOSE = 2.0, 0.5, 4.0, 0.2, 50.0


def box_cells(box):
    (x, y, z), (wide, high, deep) = box['at'], box['size']
    return {(i, k, j) for i in range(x, x + wide) for k in range(y, y + high) for j in range(z, z + deep)}


def cells_of(spec):
    """The cells to fill as {layer: {(x, z)}}."""
    wide, high, deep = spec['size']
    cells = box_cells(dict(at=[0, 0, 0], size=spec['size']))
    if thick := spec.get('walls'):
        cells -= box_cells(dict(at=[thick, 0, thick], size=[max(0, wide - 2 * thick), high, max(0, deep - 2 * thick)]))
    for box in spec.get('add', []):
        cells |= box_cells(box)
    for box in spec.get('holes', []):
        hole = box_cells(box)
        if not hole & cells:
            raise ValueError(f"fill: the hole at {box['at']} with size {box['size']} meets nothing; "
                             'count studs and layers from the corner of the fill')
        cells -= hole
    layers = {}
    for x, layer, z in cells:
        layers.setdefault(layer, set()).add((x, z))
    if not layers:
        raise ValueError('fill: the holes leave nothing to build')
    return dict(sorted(layers.items()))


def runs(cells, axis):
    """Each cell's unbroken line of cells along one axis: cell -> (first, length)."""
    found = {}
    for cell in sorted(cells, key=lambda c: (c[1 - axis], c[axis])):
        before = (cell[0] - 1, cell[1]) if axis == 0 else (cell[0], cell[1] - 1)
        found.setdefault(cell, found[before] if before in found else [cell[axis], 0])[1] += 1
    return found


def strips(cells, axis, widest, shift):
    """Split the cells into strips along ``axis``: (first cell across, width, first along, length)."""
    lanes = {}
    for cell, (first, length) in runs(cells, 1 - axis).items():
        if cell[1 - axis] != first:
            continue
        at, left = first, length
        while left:
            limit = shift if shift and at == first and length > widest else widest
            width = next(w for w in (4, 2, 1) if w <= min(limit, left))
            lanes.setdefault((at, width), []).append(cell[axis])
            at, left = at + width, left - width
    for (at, width), places in sorted(lanes.items()):
        for _, group in groupby(enumerate(sorted(places)), key=lambda p: p[1] - p[0]):  # unbroken stretches
            stretch = [place for _, place in group]
            yield at, width, stretch[0], len(stretch)


def cut(strip, axis, sizes, below):
    """Cut a strip into parts at the lowest cost; returns rectangles (x, z, wide, deep)."""
    at, width, start, length = strip
    lengths = sorted({long if short == width else short for short, long in sizes if width in (short, long)}, reverse=True)
    cell = (lambda along, across: (along, across)) if axis == 0 else (lambda along, across: (across, along))
    held = [any(cell(start + i, at + j) in below for j in range(width)) for i in range(length)]

    def seam(i):
        total = 0
        for j in range(width):
            a, b = below.get(cell(start + i - 1, at + j)), below.get(cell(start + i, at + j))
            total += SEAM if a != b and None not in (a, b) else OVER_HOLE if below and None in (a, b) else 0
        return total

    best = [(0.0, ())]
    for end in range(1, length + 1):
        options = []
        for size in lengths:
            if size > end:
                continue
            first = end - size
            cost = 1 + SINGLE * (size * width == 1) + (seam(end) if end < length else 0)
            cost += UNHELD if below and not any(held[first:end]) else 0
            options.append((best[first][0] + cost, (*best[first][1], size)))
        best.append(min(options, key=lambda o: (round(o[0], 6), [-s for s in o[1]])))
    for size in best[length][1]:
        yield (start, at, size, width) if axis == 0 else (at, start, width, size)
        start += size


def lay(cells, axis, shift, widest, sizes, below):
    """One way to lay a layer: thin walls along their length, everything else along ``axis``."""
    across, along = runs(cells, 0), runs(cells, 1)

    def way(cell):
        wide, deep = across[cell][1], along[cell][1]
        return axis if min(wide, deep) > 2 or wide == deep else int(deep > wide)

    return [part for direction in (0, 1)
            for strip in strips({c for c in cells if way(c) == direction}, direction, widest, shift)
            for part in cut(strip, direction, sizes, below)]


def owners(parts):
    return {(x + i, z + j): n for n, (x, z, wide, deep) in enumerate(parts) for i in range(wide) for j in range(deep)}


def joined(own, groups):
    """Which cells hang together once a layer lies on the groups below it: {cell: group}."""
    parent = {}

    def root(node):
        while parent.setdefault(node, node) != node:
            node = parent[node]
        return node

    for cell, part in own.items():
        top = root(('part', part))
        if cell in groups:
            parent[top] = root(groups[cell])
    return {cell: root(('part', part)) for cell, part in own.items()}


def cost(parts, below, groups):
    own = owners(parts)
    total = len(parts) + sum(SINGLE for _, _, wide, deep in parts if wide * deep == 1)
    for (x, z), part in own.items():
        for other in ((x + 1, z), (x, z + 1)):
            if own.get(other, part) != part and (x, z) in below and below.get(other, below[x, z]) != below[x, z]:
                total += SEAM
    if below:
        total += UNHELD * (len(parts) - len({own[c] for c in own.keys() & below.keys()}))
        total += LOOSE * len(set(joined(own, groups).values()))
    return total


def bridges(patch, first, sizes):
    """Parts up to two studs wide that lie inside the patch on both its first part and the rest, the largest first."""
    shapes = {shape for a, b in sizes if a <= 2 < a + b for shape in ((a, b), (b, a))}
    for wide, deep in sorted(shapes, key=lambda s: (-s[0] * s[1], s)):
        for x, z in sorted(patch):
            cells = {(x + i, z + j) for i in range(wide) for j in range(deep)}
            if cells <= patch and cells & first and cells - first:
                yield (x, z, wide, deep), cells


def tie(parts, below, groups, widest, sizes):
    """Join groups that lie side by side: cut the two parts at the gap again, with one part across it."""
    lowest = cost(parts, below, groups)
    while True:
        own = owners(parts)
        group = joined(own, groups)
        gaps = sorted({(own[a], own[b]) for a in own.keys() & below.keys() for b in ((a[0] + 1, a[1]), (a[0], a[1] + 1))
                       if b in below and group.get(b, group[a]) != group[a]})
        for one, two in gaps:
            first = {cell for cell, part in own.items() if part == one}
            patch = first | {cell for cell, part in own.items() if part == two}
            rest = [part for n, part in enumerate(parts) if n not in (one, two)]
            trials = ([*rest, bridge, *lay(patch - cells, axis, 0, width, sizes, below)]
                      for bridge, cells in islice(bridges(patch, first, sizes), 40) for axis in (0, 1) for width in {widest, 2})
            better = next((trial for trial in trials if cost(trial, below, groups) < lowest - 1e-6), None)
            if better:
                parts, lowest = better, cost(better, below, groups)
                break
        else:
            return parts


@lru_cache(maxsize=512)
def layout(key):
    """[(layer, [(x, z, wide, deep), …]), …] in studs for a fill written as JSON."""
    spec, start = json.loads(key)
    _, widest, sizes = MATERIALS[spec['with']]

    def best(cells, first, below, groups):
        ways = [lay(cells, axis, shift, widest, sizes, below) for axis in (first, 1 - first) for shift in range(widest)]
        ways = [tie(way, below, groups, widest, sizes) for n, way in enumerate(ways) if way not in ways[:n]]
        return min(ways, key=lambda way: round(cost(way, below, groups), 6))

    layers = cells_of(spec)
    bottom = min(layers)
    below, groups, last, result = {}, {}, None, []
    if start % 2:  # an odd number of layers from the origin: continue the bond of a fill that ends here
        below, last = owners(best(layers[bottom], 0, {}, {})), bottom - 1
        groups = dict.fromkeys(below, 0)
    for layer, cells in layers.items():
        if last not in (None, layer - 1):
            below, groups = {}, {}
        parts = best(cells, (layer - bottom + start) % 2, below, groups)
        below, last = owners(parts), layer
        groups = {cell: (layer, group) for cell, group in joined(below, groups if layer > bottom else {}).items()}
        result.append((layer, sorted(parts, key=lambda p: (p[1], p[0]))))
    return result


def fill_entries(entry):
    """The placements of a ``fill`` entry, named ID-LAYER-NUMBER from the bottom layer 0."""
    from .builder import rotation
    from .placement import clean, orient
    spec = entry['fill']
    height, _, sizes = MATERIALS[spec['with']]
    at = np.array(entry['at'], float)
    if 'orient' in entry:
        turn = np.array(orient(entry['orient']['up'], entry['orient'].get('x')), float)
    else:
        turn = np.array(entry['matrix'] if 'matrix' in entry else rotation('y', entry.get('yaw', 0)).rows, float)
    quarter = np.array(rotation('y', 90).rows, float)
    common = {k: entry[k] for k in ('colour', 'purpose') if k in entry}
    for layer, parts in layout(json.dumps([spec, round(-at[1] / height)], sort_keys=True)):
        for number, (x, z, wide, deep) in enumerate(parts):
            centre = np.array([(x + wide / 2) * STUD, -(layer + 1) * height, (z + deep / 2) * STUD])
            pose = turn @ quarter if deep > wide else turn
            yield dict(common, id=f"{entry['id']}-{layer}-{number}", ref=sizes[min(wide, deep), max(wide, deep)] + '.dat',
                       at=clean(at + turn @ centre, 4), matrix=clean(pose, 12))
