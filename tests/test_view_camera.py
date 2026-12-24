"""Previews fill their frame: every corner is inside, and little of the image is empty."""
from itertools import product
from types import SimpleNamespace

import numpy as np

from ldraw_tools.external import RENDER_SIZE, view_camera, view_size

SHAPES = {'castle': ((-320, -520, -200), (320, 0, 200)), 'tower': ((-40, -900, -40), (40, 0, 40)),
          'street': ((-900, -200, -60), (900, 0, 60)), 'brick': ((-20, -4, -10), (20, 24, 10)),
          'off centre': ((500, -100, 900), (700, 0, 1000))}
VIEWS = ['home', 'front', 'back', 'left', 'right', 'top', 'bottom']


def box(shape):
    return SimpleNamespace(**{k: SimpleNamespace(x=v[0], y=v[1], z=v[2]) for k, v in zip(('min', 'max'), SHAPES[shape])})


def projected(shape, view, size):
    """Corner positions as fractions of the half frame, from the LeoCAD arguments alone."""
    args = view_camera(box(shape), view, size)
    fov = float(args[args.index('--fov') + 1])
    numbers = np.array(list(map(float, args[args.index('--camera-position-ldraw') + 1:][:9]))).reshape(3, 3)
    camera, target, up = numbers
    forward = (target - camera) / np.linalg.norm(target - camera)
    right = np.cross(forward, up) / np.linalg.norm(np.cross(forward, up))
    above = np.cross(right, forward)
    low, high = map(np.array, SHAPES[shape])
    corners = np.array([[(low, high)[i][0], (low, high)[j][1], (low, high)[k][2]] for i in (0, 1) for j in (0, 1) for k in (0, 1)])
    ray = corners - camera
    depth = ray @ forward
    assert (depth > 0).all()
    half = np.tan(np.radians(fov / 2))
    return np.stack([ray @ right / depth / half / (size[0] / size[1]), ray @ above / depth / half], axis=1)


def test_the_model_fills_the_frame_and_stays_inside(subtests):
    for size, shape, view in product([RENDER_SIZE, (1000, 750)], SHAPES, VIEWS):
        with subtests.test(f'{shape}, {view}, {size}'):
            reach = np.abs(projected(shape, view, size)).max()
            assert 0.85 <= reach <= 0.98


def test_the_image_takes_the_shape_of_the_model(subtests):
    for shape, view in product(SHAPES, VIEWS):
        with subtests.test(f'{shape}, {view}'):
            size = view_size(box(shape), view)
            assert max(size) == RENDER_SIZE[0] and min(size) >= RENDER_SIZE[0] / 2
            if 2 * min(size) > max(size) + 2:  # Not at the 1:2 limit, so both directions are used.
                assert (np.abs(projected(shape, view, size)).max(axis=0) > 0.7).all()


def test_the_front_view_looks_from_minus_z():
    args = view_camera(box('castle'), 'front')
    camera_z, target_z = (float(args[args.index('--camera-position-ldraw') + i]) for i in (3, 6))
    assert camera_z < target_z
