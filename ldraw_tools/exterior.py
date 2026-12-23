"""What a model shows from each side.

LeoCAD draws the model with one flat colour per part, so every pixel of the
picture names the part that is visible there. The numbers describe an exterior;
they never pass or fail a model.
"""
from __future__ import annotations

from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from itertools import product
from math import lgamma, exp
from pathlib import Path
import re
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image

from .common import get_parts, library_path
from .document import parse_source, physical_context
from .external import cad_source, flat_camera, leocad_image

SCALE = 2.0  # LDU per pixel
LONGEST = 4000  # Pixels
SEEN = 60  # LDU² a part must show to count as visible: a sixth of a stud square
PLANE = 4  # LDU: surfaces closer than this look like one plane
FIRST_CODE = 100_000
VIEWS = {'front': ((0, 0, -1), (0, -1, 0)), 'back': ((0, 0, 1), (0, -1, 0)), 'left': ((-1, 0, 0), (0, -1, 0)),
         'right': ((1, 0, 0), (0, -1, 0)), 'top': ((0, -1, 0), (0, 0, 1))}


@dataclass
class Survey:
    items: list  # pyldraw occurrences, in file order
    pictures: dict  # view -> array of item indices, -1 where nothing shows
    scale: float
    corners: np.ndarray  # item -> the 8 corners of its body, without studs

    def area(self, view, item):
        """LDU² that this item shows in a view."""
        return float((self.pictures[view] == item).sum() * self.scale ** 2)

    def areas(self, view):
        picture = self.pictures[view]
        return np.bincount(picture[picture >= 0], minlength=len(self.items)) * self.scale ** 2

    def depths(self, view):
        """Distance of every pixel's part behind the nearest visible one, NaN where nothing shows."""
        toward = np.array(VIEWS[view][0], float)
        front = (self.corners @ toward).max(axis=1)
        picture = self.pictures[view]
        depth = np.where(picture >= 0, -front[picture], np.nan)
        return depth - np.nanmin(depth) if (picture >= 0).any() else depth


def survey(path, *, views=tuple(VIEWS), timeout=300):
    """Which part shows at every point of each view."""
    from ldraw import inspect_model
    from .appearance import body

    library = Path(library_path()).resolve()
    model, parts = physical_context(parse_source(path), get_parts())
    items = list(inspect_model(model, parts).occurrences)
    if not items:
        raise ValueError(f'{path} places no parts')
    corners = np.array([_corners(item, body(item)) for item in items])
    low, high = corners.min(axis=(0, 1)) - 6, corners.max(axis=(0, 1)) + 6  # 6: room for studs
    scale = max(SCALE, (high - low).max() / LONGEST)

    with TemporaryDirectory() as folder:
        folder = Path(folder)
        _, prepared, names = cad_source(path, library, folder)
        names = {old.casefold(): new for new, old in names.items()}
        if prepared == library:
            prepared = folder / 'coloured'
            prepared.mkdir()
            for source in library.iterdir():
                if source.name.casefold() in {'parts', 'p'}:
                    (prepared / source.name).symlink_to(source)
        colours = prepared / 'LDConfig.ldr'
        colours.unlink(missing_ok=True)
        # Steps of 37 keep neighbouring values apart; 24 bits hold more parts than any model has.
        colours.write_text('\n'.join(f'0 !COLOUR Part_{i} CODE {FIRST_CODE + i} VALUE #{37 * (i + 1):06X} EDGE #{37 * (i + 1):06X}'
                                     for i in range(len(items))) + '\n')
        scene = folder / 'parts.ldr'
        scene.write_text('0 One colour per part\n' + '\n'.join(_line(item, FIRST_CODE + i, names) for i, item in enumerate(items)) + '\n')

        def picture(view):
            toward, up = (np.array(axis, float) for axis in VIEWS[view])
            right = np.cross(-toward, up)
            size = [int(np.ceil(abs(axis) @ (high - low) / scale)) + 2 for axis in (right, up)]
            camera = flat_camera((low + high) / 2, toward, up, size[1] * scale)
            target = leocad_image(scene, prepared, folder / f'{view}.png', size, camera, timeout=timeout,
                                  samples=1, shading='flat', line_width=0)
            pixels = np.array(Image.open(target).convert('RGBA')).astype(int)
            value = (pixels[..., 0] << 16 | pixels[..., 1] << 8 | pixels[..., 2])
            # Glass and prints keep colours of their own; those pixels stay unnamed.
            known = (pixels[..., 3] > 0) & (value % 37 == 0) & (value > 0) & (value <= 37 * len(items))
            return np.where(known, value // 37 - 1, -1)

        with ThreadPoolExecutor(3) as pool:
            pictures = dict(zip(views, pool.map(picture, views)))
    return Survey(items, pictures, scale, corners)


def _corners(item, shape):
    box = (shape[1], shape[2]) if shape else None
    if box is None:
        bounds = item.local.bounds
        box = [[getattr(corner, axis) for axis in 'xyz'] for corner in (bounds.min, bounds.max)] if bounds else [[0] * 3] * 2
    matrix, at = np.array(item.occurrence.matrix.rows, float), item.occurrence.position
    return np.array(list(product(*zip(*box))), float) @ matrix.T + [at.x, at.y, at.z]


def _line(item, colour, names):
    o = item.occurrence
    numbers = (o.position.x, o.position.y, o.position.z, *(v for row in o.matrix.rows for v in row))
    return ' '.join(['1', str(colour), *map(str, numbers), names.get(o.reference.casefold(), o.reference)])


def measure(path, *, seen=None):
    """The exterior in numbers: visible variety, depth of the front and studs left bare."""
    seen = seen or survey(path)
    parts = get_parts()
    codes = [item.occurrence.part_code.casefold() for item in seen.items]
    visible = np.max([seen.areas(view) for view in seen.pictures], axis=0) >= SEEN
    moulds = Counter(re.sub(r'(?<=\d)[a-z]?(p[a-z0-9]+)?$', '', code) for code, shown in zip(codes, visible) if shown)
    top = seen.areas('top') if 'top' in seen.pictures else np.zeros(len(codes))
    ground = np.array(['baseplate' in parts.by_code.get(code, '').casefold() for code in codes])
    studs = _bare_studs(seen, ground)
    return dict(parts=len(codes), visible_parts=int(visible.sum()), moulds=len(moulds), moulds_per_100=_rarefied(moulds, 100),
                bare_studs=studs, bare_stud_share=round(studs * 400 / max(top[~ground].sum(), 1), 3),
                **{view: _side(seen, view) for view in seen.pictures if view != 'top'})


def _side(seen, view):
    depth = seen.depths(view)
    planes, counts = np.unique(np.round(depth[~np.isnan(depth)] / PLANE), return_counts=True)
    stud = int(round(20 / seen.scale))
    steps = [np.abs(depth[stud:] - depth[:-stud]), np.abs(depth[:, stud:] - depth[:, :-stud])]
    pairs = np.concatenate([s[~np.isnan(s)] for s in steps])
    shown, colours = seen.areas(view), Counter()
    for item, area in zip(seen.items, shown):
        colours[item.occurrence.colour.code] += area
    return dict(flatness=round(float(counts.max() / counts.sum()), 3), levels=int((counts > 0.01 * counts.sum()).sum()),
                relief=round(float((pairs >= PLANE).mean()), 3), colours=sum(1 for area in colours.values() if area > 0.02 * shown.sum()))


def _bare_studs(seen, ground):
    """Upright studs visible from above, baseplates aside."""
    if 'top' not in seen.pictures:
        return 0
    picture = seen.pictures['top']
    toward, up = (np.array(axis, float) for axis in VIEWS['top'])
    right = np.cross(-toward, up)
    middle = (seen.corners.min(axis=(0, 1)) + seen.corners.max(axis=(0, 1))) / 2
    count = 0
    for index, item in enumerate(seen.items):
        if ground[index]:
            continue
        for stud in {tuple(np.round([s.position.x, s.position.y, s.position.z], 1)) for s in item.connections
                     if s.kind.value == 'stud' and s.role.value == 'male' and s.axis.y < -0.99}:
            offset = np.array(stud) - middle
            x, y = offset @ right / seen.scale + picture.shape[1] / 2, picture.shape[0] / 2 - offset @ up / seen.scale
            count += picture[int(y), int(x)] == index
    return int(count)


def _rarefied(counts, size):
    """Distinct moulds to expect among ``size`` visible parts, so that small and large models compare."""
    total = sum(counts.values())
    if total <= size:
        return len(counts)

    def ways(n):
        return lgamma(n + 1) - lgamma(size + 1) - lgamma(n - size + 1)
    return round(sum(1 - (exp(ways(total - n) - ways(total)) if total - n >= size else 0) for n in counts.values()), 1)
