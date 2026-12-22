"""Reviewed exterior profiles and straight runs in a section's local frame."""
from collections import defaultdict
from dataclasses import dataclass

import numpy as np

from .common import jsonable
from .placement import clean, proper

RECTANGLE = 'design.merge-rectangular'
SLOPE = 'design.merge-slope'
EPS = 1e-4
QUARTER = np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])

# Exact codes only. The collision profiles also contain embossed and ribbed parts.
PLAIN = {
    'brick': '3001 3002 3003 3004 3005 3007 3008 3009 3010 3622',
    'plate': '3020 3021 3022 3023b 3024 3710 3666 3460 3034 3031 3032 3036 3623 3795 60479',
    'tile': '3068b 3070b 3069b 63864 2431 6636 4162 87079 69729',
}
FAMILY = {code: family for family, codes in PLAIN.items() for code in codes.split()}


@dataclass(frozen=True)
class Slope:
    # Plain moulds in order of width in studs. Only local X may grow.
    widths: tuple[str, ...]
    # Exterior from toe to crest in part-local (z, y) LDU, relative to the
    # actual catalogue origin. Do not feed these into rectangular body SAT.
    surface: tuple
    bottom: float
    studded: bool


SLOPES = {
    'slope-31': Slope(('54200', '85984', '7825', '7835'), ((-10,-4), (6,-13.6), (10,-13.6)), 0, False),
    'slope-45': Slope(('3040b', '3039', '3038', '3037'), ((-30,20), (-10,0), (10,0)), 24, True),
    'slope-33': Slope(('4286', '3298', '4161', '3297'), ((-50,20), (-10,0), (10,0)), 24, True),
    'slope-18': Slope(('60477', '30363'), ((-70,20), (-10,0), (10,0)), 24, True),
    'slope-65': Slope(('60481a', '3678b'), ((-30,44), (-10,0), (10,0)), 48, True),
    'curved-2': Slope(('11477', '15068'), ((-20,-4), (-14.436,-7.5316), (-8.284,-10.5099),
                       (-1.648,-12.8827), (5.36,-14.6036), (12.616,-15.6524), (20,-16)), 0, False),
}
SUPPORTED = {**FAMILY, **{code: name for name, slope in SLOPES.items() for code in slope.widths}}


@dataclass(frozen=True)
class Run:
    family: str
    members: tuple   # authored order, first ID is retained
    target: dict
    row: int
    start: int
    seams: tuple     # (left, right, local width axis, side) on each removed boundary

    @property
    def rule(self):
        return SLOPE if self.family in SLOPES else RECTANGLE


@dataclass
class Segment:
    ordinal: int
    axis: int
    sign: int
    width: int
    start: float
    position: np.ndarray
    rotation: np.ndarray


def _rows(members, regular):
    """Group full-width strips, even when the adjoining rectangles are turned."""
    rows = defaultdict(list)
    for ordinal, item in members.items():
        occ = item.occurrence
        code = occ.part_code.casefold()
        family = SUPPORTED[code]
        slope = SLOPES.get(family)
        position = np.array(jsonable(occ.piece.position))
        rotation = np.array(occ.piece.matrix.rows, dtype=float)
        if not proper(rotation):
            continue
        if slope:
            sizes = (slope.widths.index(code) + 1,)
        else:
            sizes = (regular[code]['x_studs'], regular[code]['z_studs'])
        for axis, width in enumerate(sizes):
            along = rotation[:, 2 * axis]
            sign = 1 if along[np.argmax(abs(along))] > 0 else -1
            direction = sign * along
            centre = float(position @ direction)
            # Direction, normal and cross-section identify one row. Slopes
            # additionally have a directed fall, so a half turn is significant.
            across = position - centre * direction
            key = (family, sign if slope else sizes[1-axis],
                   *np.round(np.concatenate((direction, rotation[:, 1], across)), 4))
            rows[key].append(Segment(ordinal, axis, sign, width, centre - 10 * width, position, rotation))
    return rows


def discover(members, regular, skipped):
    """Enumerate bounded windows, including those with no intermediate pair size."""
    targets = {}
    for code, family in FAMILY.items():
        p = regular[code]
        x, z = p['x_studs'], p['z_studs']
        targets[family, x, z] = code, False
        if x != z:
            targets[family, z, x] = code, True

    found = []
    for row, ((family, span, *_), segments) in enumerate(_rows(members, regular).items()):
        slope = SLOPES.get(family)
        segments.sort(key=lambda s: s.start)
        for start, first in enumerate(segments):
            width = first.width
            for end in range(start + 1, min(start + 4, len(segments))):
                last = segments[end]
                if abs(last.start - first.start - width * 20) > EPS:
                    break
                width += last.width
                group = segments[start:end+1]
                # Match the original pair rule's orientation and source order.
                anchor = max(group, key=lambda s: s.ordinal)
                if slope:
                    target = (slope.widths[width - 1], False) if width <= len(slope.widths) else None
                else:
                    size = (span, width) if anchor.axis else (width, span)
                    target = targets.get((family, *size))
                if not target:
                    if len(group) == 2:
                        skipped['no_reviewed_slope' if slope else 'no_reviewed_rectangle'] += 1
                    continue
                code, turn = target
                axis = anchor.rotation[:, 2*anchor.axis] * anchor.sign
                offset = first.start - anchor.start + 10 * (width - anchor.width)
                at = anchor.position + axis * offset
                matrix = anchor.rotation @ QUARTER if turn else anchor.rotation
                ids = tuple(sorted(s.ordinal for s in group))
                seams = tuple((s.ordinal, t.ordinal, 2*s.axis, s.sign) for s, t in zip(group, group[1:]))
                run = Run(family, ids, dict(ref=code+'.dat', at=clean(at), matrix=clean(matrix)), row, start, seams)
                # Keep the original rectangle pair order for reports and limited budgets.
                order = (bool(slope), len(group), anchor.ordinal, anchor.axis,
                         anchor.sign if first is anchor else -anchor.sign, ids)
                found.append((order, run))
    for _, run in sorted(found, key=lambda entry: entry[0]):
        yield run


def adjacent_pairs(members, regular, skipped):
    """The original rectangular pair interface used by the policy studies."""
    for run in discover(members, regular, skipped):
        if run.rule == RECTANGLE and len(run.members) == 2:
            yield *run.members, run.target
