"""What a model shows from each side.

LeoCAD draws the model with one flat colour per part, so every pixel of the
picture names the part that is visible there.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image

from .common import get_parts, library_path
from .document import parse_source, physical_context
from .external import cad_source, flat_camera, leocad_image

SCALE = 2.0  # LDU per pixel
LONGEST = 4000  # Pixels
FIRST_CODE = 100_000
VIEWS = {'front': ((0, 0, -1), (0, -1, 0)), 'back': ((0, 0, 1), (0, -1, 0)), 'left': ((-1, 0, 0), (0, -1, 0)),
         'right': ((1, 0, 0), (0, -1, 0)), 'top': ((0, -1, 0), (0, 0, 1))}


@dataclass
class Survey:
    items: list  # pyldraw occurrences, in file order
    pictures: dict  # view -> array of item indices, -1 where nothing shows
    scale: float  # LDU per pixel

    def area(self, view, item):
        """LDU² that this item shows in a view."""
        return float((self.pictures[view] == item).sum() * self.scale ** 2)

    def areas(self, view):
        picture = self.pictures[view]
        return np.bincount(picture[picture >= 0], minlength=len(self.items)) * self.scale ** 2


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
    return Survey(items, pictures, scale)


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
