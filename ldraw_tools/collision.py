"""Conservative box tests; connector metadata is not a solid-volume model."""
from __future__ import annotations

import numpy as np

from .common import jsonable

TOLERANCE = 1e-5  # LDU; touching faces are not penetration.
ROUNDING = 0.5  # LDU of body overlap that is CAD rounding, as in ldraw-mujoco: parts at an angle rarely fit exactly.
ROOF = 4  # LDU; the solid top of a brick or plate above its hollow underside.


def oriented_box(item, profile=None):
    matrix = np.asarray(item.occurrence.matrix.rows, dtype=float)
    if not np.allclose(matrix.T @ matrix, np.eye(3), atol=1e-6, rtol=0):
        return None
    if profile is None:
        bounds = item.local.bounds
        if bounds is None:
            return None
        low, high = np.array(jsonable(bounds.min)), np.array(jsonable(bounds.max))
    else:
        x, z, h = profile['x_studs'] * 10, profile['z_studs'] * 10, profile['height']
        low, high = np.array([-x, 0, -z]), np.array([x, h, z])
    centre = matrix @ ((low + high) / 2) + np.array(jsonable(item.occurrence.position))
    return centre, matrix, (high - low) / 2


def separation(first, second, tolerance=TOLERANCE):
    """15-axis separating-axis test returning (depth, unit axis) or None.

    The axis points from the first box toward the second, so moving the second
    box by depth * axis separates them along the shallowest direction.
    """
    ca, aa, ha = first
    cb, ab, hb = second
    axes = [*aa.T, *ab.T, *(np.cross(a, b) for a in aa.T for b in ab.T)]
    best = None
    for axis in axes:
        length = np.linalg.norm(axis)
        if length < 1e-10:
            continue
        axis = axis / length
        offset = (cb-ca) @ axis
        depth = np.abs(aa.T @ axis) @ ha + np.abs(ab.T @ axis) @ hb - abs(offset)
        if depth <= tolerance:
            return None
        if best is None or depth < best[0]:
            best = (float(depth), axis if offset >= 0 else -axis)
    return best


def penetration(first, second, tolerance=TOLERANCE):
    """15-axis separating-axis test. None means separated or touching."""
    found = separation(first, second, tolerance)
    return None if found is None else found[0]


def across_underside(first, second, depth, axis):
    """One body stands at right angles in the hollow underside of the other, so the boxes cannot tell whether they clash."""
    (_, a, ha), (_, b, hb) = first, second
    return abs(a[:, 1] @ b[:, 1]) < 0.1 and any(push @ down > 0.999 and depth <= 2 * half - ROOF + TOLERANCE
                                                for push, down, half in ((axis, a[:, 1], ha[1]), (-axis, b[:, 1], hb[1])))


def collision_pairs(inspection, regular, *, moving=None):
    """Yield AABB candidates, refined by oriented geometry/body envelopes.

    With moving indices, check only cross-boundary pairs; a rigid move preserves
    all internal relationships. The final model still needs full validation.
    """
    boxes = {o.index: oriented_box(o) for o in inspection.occurrences}
    bodies = {o.index: oriented_box(o, regular[o.occurrence.part_code.casefold()])
              for o in inspection.occurrences if o.occurrence.part_code.casefold() in regular}
    ordered = sorted(inspection.occurrences, key=lambda o: o.bounds.min.x)
    for i, first in enumerate(ordered):
        a = np.array([jsonable(first.bounds.min), jsonable(first.bounds.max)])
        for j in range(i + 1, len(ordered)):
            second = ordered[j]
            if second.bounds.min.x >= a[1, 0] - TOLERANCE:
                break
            if moving is not None and (first.index in moving) == (second.index in moving):
                continue
            b = np.array([jsonable(second.bounds.min), jsonable(second.bounds.max)])
            depths = np.minimum(a[1], b[1]) - np.maximum(a[0], b[0])
            if not np.all(depths > TOLERANCE):
                continue
            indices = [first.index, second.index]
            status, depth, oriented, push = 'review_aabb_only', None, None, None
            ba, bb = boxes[first.index], boxes[second.index]
            if ba is not None and bb is not None:
                oriented = penetration(ba, bb)
                status = 'oriented_bounds_separated' if oriented is None else 'review_oriented_bounds'
            ba, bb = bodies.get(first.index), bodies.get(second.index)
            if status != 'oriented_bounds_separated' and ba is not None and bb is not None:
                found = separation(ba, bb, ROUNDING)
                if found is None:
                    status = 'stud_zone_overlap_review_connections'
                elif not across_underside(ba, bb, *found):
                    status, (depth, axis) = 'rectangular_body_overlap', found
                    push = [round(float(v), 4) + 0.0 for v in axis * depth]
            yield dict(instances=indices, depths=depths.tolist(), status=status,
                       body_penetration=depth, oriented_penetration=oriented,
                       **({'separation': push} if push is not None else {}))
