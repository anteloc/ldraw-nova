"""Conservative surface and visibility checks for design suggestions."""
from functools import cached_property

import numpy as np

from .appearance import inside, ray_hits, vector
from .collision import oriented_box
from .lint_runs import FAMILY, SLOPES, SUPPORTED
from .placement import clean

RISK = {'low_risk': 0, 'unknown': 1, 'visible_seam': 2, 'incompatible': 3}


def slope_matches(item):
    """Check the admitted side profile and exterior studs against the installed mould."""
    code = item.occurrence.part_code.casefold()
    profile = SLOPES[SUPPORTED[code]]
    half = 10 * (profile.widths.index(code) + 1)
    bounds = item.local.bounds
    if not bounds or not np.allclose([bounds.min.x, bounds.max.x, bounds.min.z, bounds.max.z, bounds.max.y],
                                     [-half, half, profile.surface[0][0], profile.surface[-1][0], profile.bottom],
                                     rtol=0, atol=0.001):
        return False
    points = {(round(p.x, 3), round(p.z, 3), round(p.y, 3)) for p in item.local.points}
    if not all((x, z, round(y, 3)) in points for x in (-half, half) for z, y in profile.surface):
        return False
    # 15068 also has an inward-facing stud underneath the curve.
    studs = {tuple(vector(f.position)) for f in item.local.connections
             if str(f.kind) == 'stud' and f.axis.y < -0.999}
    expected = {(x, 0, 0) for x in range(10-half, half, 20)} if profile.studded else set()
    return studs == expected


def seam_samples(code, axis, sign, regular):
    """Sample the perimeter of the shared face, in the original part's axes."""
    if code in FAMILY:
        profile = regular[code]
        width, depth = profile['x_studs'] * 10, profile['z_studs'] * 10
        if axis == 2:
            width, depth = depth, width
        bottom = profile['height']
        surface = ((-depth, 0), (depth, 0))
    else:
        slope = SLOPES[SUPPORTED[code]]
        width = 10 * (slope.widths.index(code) + 1)
        bottom, surface = slope.bottom, slope.surface
    # Walk around the end of the part. Each segment supplies its own outward normal.
    start, end = surface[0][0], surface[-1][0]
    # The curved pilot seats on two levels.
    underside = ((end, -8), (0, -8), (0, bottom)) if SUPPORTED[code] == 'curved-2' else ((end, bottom),)
    outline = (*surface, *underside, (start, bottom), surface[0])
    for (z, y), (zz, yy) in zip(outline, outline[1:]):
        dy, dz = yy-y, zz-z
        normal = np.array([0., -dz, dy])
        count = max(1, int(np.ceil(np.hypot(dy, dz) / 20)))
        for j in range(count):
            t = (j + 0.5) / count
            at = np.array([width*sign, y + t*dy, z + t*dz])
            order = [0, 1, 2] if axis == 0 else [2, 1, 0]
            yield at[order], normal[order] / np.linalg.norm(normal)


class Visibility:
    def __init__(self, index, regular):
        self.index = index
        self.regular = regular
        self.cache = {}

    @cached_property
    def opaque_blocks(self):
        colours = self.index.library.colours_by_code
        blocks = {}
        for item in self.index.scene.occurrences:
            code = item.occurrence.part_code.casefold()
            colour = colours.get(item.occurrence.colour.code)
            if code in FAMILY and colour and not colour.is_transparent:
                box = oriented_box(item, self.regular[code])
                if box is not None:
                    blocks[item.index] = box
        return blocks

    def seam(self, item, axis, sign, neighbour):
        key = item.index, axis, sign, neighbour.index
        if key in self.cache:
            return self.cache[key]
        occ = item.occurrence
        rotation, position = np.array(occ.matrix.rows), vector(occ.position)
        lo, hi = self.index.bounds
        status = 'low_risk'
        sample = None
        for point, normal in seam_samples(occ.part_code.casefold(), axis, sign, self.regular):
            origin = position + rotation @ point
            direction = rotation @ normal
            probe = origin + 0.01 * direction
            hits = ray_hits(probe, direction, lo, hi, np.inf)
            hits[[item.index, neighbour.index]] = False
            if not hits.any():
                status, sample = 'visible_seam', (origin, direction)
                break
            # A distant obstruction or the empty corner of a rotated AABB
            # does not establish concealment. Require an adjacent solid body.
            if status == 'low_risk':
                sample = origin, direction
                if not any(i in self.opaque_blocks and inside(probe[None, :], self.opaque_blocks[i])[0]
                           for i in np.flatnonzero(hits)):
                    status = 'unknown'
        result = dict(assessment=status, sample_ldu=clean(sample[0]), outward=clean(sample[1]))
        self.cache[key] = result
        return result

    def assess(self, run, instances, evidence):
        for instance, row in zip(instances, evidence, strict=True):
            row['seams'] = [dict(between=[a, b], **self.seam(instance[a], axis, sign, instance[b]))
                            for a, b, axis, sign in run.seams]
        return max((s['assessment'] for row in evidence for s in row['seams']), key=RISK.get)
