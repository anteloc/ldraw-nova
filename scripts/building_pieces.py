#!/usr/bin/env python3
"""Write the building pieces in examples/pieces: a plan to include, the reviewed model and its preview.

    .venv/bin/python scripts/building_pieces.py [NAME...]

A piece fills a hole in a wall. Its origin is the lower left front corner of that hole: x runs right in
studs, p runs up in plates, z runs into the house in studs and the street is at negative z. Colour WALL
takes the colour given where the piece is placed.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from functools import cache
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
OUT = ROOT / 'examples/pieces'
AUTHOR = 'Claude Opus 5.6'
WALL, WHITE, STONE, GREY, BLACK, RED, BROWN, CLEAR, GOLD = 16, 15, 71, 72, 0, 4, 70, 47, 297
GREEN, LIME, PINK, YELLOW, PALE_BLUE = 2, 10, 29, 14, 43
PLATES = {1: '3024', 2: '3023b', 3: '3623', 4: '3710', 6: '3666', 8: '3460', 10: '4477'}
TILES = {1: '3070b', 2: '3069b', 3: '63864', 4: '2431', 6: '6636', 8: '4162'}


class Piece:
    def __init__(self, name, description):
        self.name, self.description, self.items, self.count = name, description, [], {}

    def add(self, ref, colour, at, matrix=None):
        n = self.count[ref] = self.count.get(ref, 0) + 1
        item = dict(id=f'{ref}-{n}', ref=f'{ref}.dat', colour=colour, at=[round(float(v), 3) for v in at])
        if matrix is not None:
            item['matrix'] = np.asarray(matrix).round(6).tolist()
        self.items.append(item)

    def put(self, ref, colour, x, z, p, yaw=0):
        """Upright: the low corner of the turned body at (x, z), its underside at p."""
        turn = np.array({0: [[1, 0, 0], [0, 1, 0], [0, 0, 1]], 90: [[0, 0, 1], [0, 1, 0], [-1, 0, 0]],
                         180: [[-1, 0, 0], [0, 1, 0], [0, 0, -1]], 270: [[0, 0, -1], [0, 1, 0], [1, 0, 0]]}[yaw])
        low, high = body(ref)
        corners = np.array([[a, b, c] for a in (low[0], high[0]) for b in (low[1], high[1]) for c in (low[2], high[2])]) @ turn.T
        self.add(ref, colour, (20 * x - corners[:, 0].min(), -8 * p - high[1], 20 * z - corners[:, 2].min()), turn if yaw else None)

    def face(self, ref, colour, x, p, z_ldu, spin=0):
        """Against the wall, studs to the street: its centre at (x, p), its underside at z_ldu."""
        c, s = {0: (1, 0), 90: (0, 1), 180: (-1, 0)}[spin]
        self.add(ref, colour, (20 * x, -8 * p, z_ldu - body(ref)[1][1]), [[c, 0, s], [s, 0, -c], [0, 1, 0]])

    def leaf(self, ref, colour, x, z, p, yaw=0):
        """A 1 x 1 plant part centred on cell (x, z)."""
        self.add(ref, colour, (20 * x + 10, -8 * (p + 1), 20 * z + 10), [[0, 0, 1], [0, 1, 0], [-1, 0, 0]] if yaw else None)

    def plan(self):
        steps = [self.items[i:i + 12] for i in range(0, len(self.items), 12)]
        return dict(version=1, author=AUTHOR, license='CC-BY-NC', sections=[dict(name=f'{self.name}.ldr', description=self.description, steps=steps)])


@cache
def library():
    from ldraw_tools.common import get_parts
    return get_parts()  # scans the whole library on every call


@cache
def body(ref):
    """Low and high corner of a part without its studs."""
    from ldraw_tools.placement import interfaces
    box = interfaces(library(), ref)['body']
    return box['min'], box['max']


def arched_head(s, p):
    """Fanlight, arch and clear bricks that close the fanlight, 6 plates high; one more layer must hold the bricks."""
    s.put('20309', WHITE, 1, 0, p)
    s.put('15254', STONE, 0, 0, p)
    s.put('3010', CLEAR, 1, 1, p)
    s.put('3010', CLEAR, 1, 1, p + 3)


def panes(s, rows, p):
    """Two glazed frames side by side in a stone surround; rows of 2 or 3 bricks."""
    for bricks in rows:
        for x in (1, 3):
            s.put({2: '60592c01', 3: '60593c01'}[bricks], WHITE, x, 0, p)
        p += 3 * bricks


def jambs(s, bricks, p):
    for x in (0, 5):
        q, left = p, bricks
        while left:
            n = 3 if left != 4 and left >= 3 else min(left, 2)
            for part in {3: ['14716'], 2: ['3005', '3005'], 1: ['3005']}[n]:
                s.put(part, STONE, x, 0, q)
                q += 9 if n == 3 else 3
            left -= n


def keystone(s, p):
    """The layer above the arch: it holds the clear bricks and the keystone. One plate high."""
    for x in (0, 5):
        s.put('3024', WALL, x, 0, p)
    for x in (1, 4):
        s.put('3023b', WALL, x, 0, p, 90)
    s.add('99781', STONE, (60, -8 * (p + 1), 10))
    s.face('15573', STONE, 3, p + 1 - 1.25, -4)
    s.face('54200', STONE, 3, p + 1 - 1.25, -12)


def arched_window(flowers=False):
    s = Piece('arched-window-flowers' if flowers else 'arched-window', 'Arched window with a stone surround, a keystone and '
              + ('a flower box' if flowers else 'a white sill') + '. Hole 6 studs x 7 bricks, 2 studs deep; reaches 1 stud out.')
    s.put('3020', BROWN if flowers else WHITE, 1, -1, 0)
    s.put('3710' if flowers else '2431', BROWN if flowers else WHITE, 1, -1, 1)
    s.put('3710', WHITE, 1, 0, 1)
    for x in (0, 5):
        s.put('3024', WALL, x, 0, 0)
        s.put('3024', STONE, x, 0, 1)
    if flowers:
        s.leaf('32607', GREEN, 1, -1, 2, 90)
        s.leaf('32607', GREEN, 4, -1, 2)
        for x in (2, 3):
            s.leaf('24866', LIME, x, -1, 2)
            s.leaf('24866', GREEN, x, -1, 3)
        for x, p, colour in ((1, 3, PINK), (2, 4, WHITE), (3, 4, YELLOW), (4, 3, PINK)):
            s.leaf('24866', colour, x, -1, p)
    jambs(s, 4, 2)
    panes(s, (2, 2), 2)
    arched_head(s, 14)
    keystone(s, 20)
    return s


def arched_door():
    s = Piece('arched-door', 'Glazed double door with a fanlight, for a balcony. Hole 6 studs x 9 bricks, 2 studs deep.')
    jambs(s, 6, 0)
    panes(s, (3, 3), 0)
    arched_head(s, 18)
    s.put('3020', WALL, 1, 0, 24)
    for x in (0, 5):
        s.put('3024', WALL, x, 0, 24)
    for p in (25, 26):
        s.put('3666', WALL, 0, 0, p)
    return s


def shop_window():
    s = Piece('shop-window', 'Shop window under a striped awning. Hole 6 studs x 8 bricks, 2 studs deep; the awning reaches 3.6 studs out.')
    s.put('6636', WALL, 0, 0, 0)
    s.put('3666', WALL, 0, 1, 0)
    for x in (0, 2, 4):
        for p in (1, 10):
            s.put('60593c01', WHITE, x, 1, p)
    s.put('3795', WALL, 0, 0, 19)
    s.put('3032', WHITE, 0, -2, 20)
    for x in (1, 3, 5):
        s.add('99781', WHITE, (20 * x, -8 * 21, -50))
    for x in range(6):
        colour = (RED, WHITE)[x % 2]
        s.put('60477', colour, x, -3, 21)
        s.face('24246', colour, x + .5, 21 - 1.25, -64)
    s.put('3009', WALL, 0, 1, 21)
    return s


def entrance():
    s = Piece('entrance', 'Recessed glass door on a step between two windows, under a panel with a gold rosette. '
              'Hole 8 studs x 9 bricks, 4 studs deep; the floor must reach 3 studs in.')
    for x in (0, 6):
        s.put('3004', GREY, x, 2, 0)
        s.put('3068b', STONE, x, 0, 0)
        for p in (3, 12):
            s.put('60593c01', WHITE, x, 2, p)
    for p in (0, 1):
        s.put('3710', STONE, 2, 2, p)
    s.put('3020', STONE, 2, 0, 0)
    s.put('87079', STONE, 2, 0, 1)
    s.put('60596', WHITE, 2, 2, 2)
    s.add('60616b', CLEAR, (48, -160, 55))
    s.put('3710', WHITE, 2, 2, 20)
    s.put('3035', WALL, 0, 0, 21)
    for x in (0, 2, 4, 6):
        s.put('22885', WALL, x, 0, 22)
    s.face('15535', GOLD, 4, 24.5, 0)
    for x in (1.5, 6.5):
        s.face('26603', WALL, x, 24.5, 0)
    return s


def bay_window():
    s = Piece('bay-window', 'Bay window with four columns; its roof is a balcony with a black railing. Hole 10 studs x 9 bricks, 1 stud deep; '
              'reaches 3 studs out and hangs 1 brick lower in front of the wall. Set arched-door on top of it, 2 studs in.')
    s.add('3676', WHITE, (150, 0, -10))
    s.add('3676', WHITE, (50, 0, -10), [[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
    for x in (3, 5):
        s.put('3660b', WHITE, x, -2, -3)
    s.put('3034', WHITE, 1, -1, 0)
    for x in (1, 8):
        s.put('3024', WHITE, x, -2, 0)
    for x in (2, 6):
        s.put('15573', WHITE, x, -2, 0)
    s.put('3069b', WHITE, 4, -2, 0)
    s.put('3460', WHITE, 1, -1, 1)
    for x in (1, 3, 5, 7):
        for p in (2, 11):
            s.put('60593c01', WHITE, x, -1, p)
    for x in (1, 2.5, 6.5, 8):
        s.put('43888', WHITE, x, -2, 1)
    for x in (1, 8):
        s.put('3024', WHITE, x, -2, 19)
    for x in (2.5, 6.5):
        s.put('3070b', WHITE, x, -2, 19)
    s.put('3034', WHITE, 1, -2, 20)
    s.put('3460', WHITE, 1, 0, 20)
    for x in (1, 3, 5, 7):
        s.put('3700', STONE, x, -2, 21)
        s.add('4274', WHITE, (20 * x + 20, -8 * 22.75, -40), [[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
    s.put('3007', STONE, 1, -1, 21)
    for x in (0, 9):  # the wall beside the bay
        s.put('2453b', WALL, x, 0, 0)
        s.put('14716', WALL, x, 0, 15)
    s.put('3030', WHITE, 0, -3, 24)
    s.put('4477', WHITE, 0, -3, 25)
    for x in (1, 5):
        s.put('87079', STONE, x, -2, 25)
    for x in (0, 9):
        s.put('3023b', WHITE, x, -2, 25, 90)
    for p in (25, 26):
        s.put('4477', WALL, 0, 0, p)
    for x in (1, 5):
        s.put('19121', BLACK, x, -3, 26)
    s.put('4162', BLACK, 1, -3, 32)
    for x in (0, 9):
        for p in (26, 29):
            for z in (-3, -2, -1):
                s.put('3062b', BLACK, x, z, p)
        s.put('63864', BLACK, x, -3, 32, 90)
    return s


def cornice(end=False):
    """Three bricks high. The end piece is 8 wide and runs 1 stud past the corner at its left."""
    wide = 8 if end else 4
    s = Piece('cornice-end' if end else 'cornice', (
        'Left end of the cornice, 1 stud past the corner; mirror x gives the right end. Hole 8 studs x 3 bricks' if end else
        'Cornice with a bracket every 2 studs; repeat it between two cornice-end pieces. Hole 4 studs x 3 bricks') + ', 1 stud deep; reaches 1 stud out.')

    def rail(z, p, start=0):
        for x in range(start, wide, 2):
            s.put('32028', WHITE, x, z, p)
    rail(-.45, 0)
    s.put(PLATES[wide], WHITE, 0, 0, 1)
    s.put(PLATES[wide], WHITE, 0, 0, 2)
    for x in range(0, wide, 2):
        s.put('11211', WHITE, x, 0, 3)
        s.face('15573', WHITE, x + 1, 6 - 1.25, 0)
        s.face('3024', WHITE, x + 1, 6 - 1.25, -8)
        s.add('11477', WHITE, (20 * x + 20, -8 * 4.75 + 10, -8), [[1, 0, 0], [0, 0, -1], [0, 1, 0]])
    if end:
        s.put('3021', WHITE, -1, -1, 6)
        s.put('3795', WHITE, 2, -1, 6)
        s.put('3024', WHITE, -1, -1, 7)
        s.put('3024', WHITE, -1, 0, 7)
        s.put('3070b', WHITE, -1, -1, 8)
        s.put('3070b', WHITE, -1, 0, 8)
    else:
        s.put('3020', WHITE, 0, -1, 6)
    rail(-1.45, 7)
    s.put(PLATES[wide], WHITE, 0, 0, 7)
    s.put(TILES[wide], WHITE, 0, -1, 8)
    s.put(PLATES[wide], WHITE, 0, 0, 8)
    return s


def pediment():
    s = Piece('pediment', 'Half-round pediment with a round window and a finial, 10 studs wide and 13 plates high plus the finial. '
              'Stands on top of a cornice or wall, 2 studs deep.')
    s.put('3832', WHITE, 0, 0, 0)
    for x in (0, 9):
        s.put('3024', WHITE, x, 0, 1)
    s.put('4162', WHITE, 1, 0, 1)
    s.put('4477', WHITE, 0, 1, 1)
    s.add('5845', WHITE, (90, -96, 10), [[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
    s.add('5845', WHITE, (110, -96, 10), [[0, 0, -1], [0, 1, 0], [1, 0, 0]])
    s.put('15573', WHITE, 4, 0, 11)
    for p in (2, 3):
        s.put('3460', WALL, 1, 1, p)
    s.put('3622', WALL, 1, 1, 4)
    s.put('3700', WALL, 4, 1, 4)
    s.put('3622', WALL, 6, 1, 4)
    for x in (0, 9):
        s.put('3070b', WHITE, x, 1, 2)
    for p, start, length in ((7, 2, 6), (8, 2, 6), (9, 3, 4)):  # every step ends in a tile, not in bare studs
        s.put(PLATES[length], WALL, start, 1, p)
        if p != 8:
            for x in (start - 1, start + length):
                s.put('3070b', WALL, x, 1, p)
    s.put('2431', WALL, 3, 1, 10)
    s.add('4274', WHITE, (100, -8 * 5.75, 20), [[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
    s.face('18674', WHITE, 5, 5.75, 20)
    s.add('7610', WHITE, (100, -8 * 5.75, 4), [[1, 0, 0], [0, 0, -1], [0, 1, 0]])
    s.face('98138', PALE_BLUE, 5, 5.75, 4)
    s.put('3062b', STONE, 4.5, 0, 12)
    s.put('4589', STONE, 4.5, 0, 15)
    s.add('20952', STONE, (100, -8 * 18 - 16, 10))
    return s


PIECES = {p.name: p for p in (arched_window(), arched_window(True), arched_door(), shop_window(), entrance(), bay_window(), cornice(), cornice(True), pediment())}


def write(piece):
    from ldraw_tools.builder import build_plan, load_plan
    plan = OUT / f'{piece.name}.plan.json'
    head, items = json.dumps(piece.plan() | {'sections': []}), piece.plan()['sections'][0]
    steps = ',\n  '.join('[' + ',\n   '.join(json.dumps(item) for item in step) + ']' for step in items['steps'])
    plan.write_text(head[:-2] + f'{{"name": "{items["name"]}", "description": {json.dumps(items["description"])}, "steps": [\n  {steps}]}}]}}\n')
    model = OUT / f'{piece.name}.mpd'
    text, _, problems = build_plan(load_plan(sample(plan)), library())
    model.write_bytes(text.encode())
    preview(model)
    return [f"{piece.name}: {p['severity']} {p['code']} {p['message']}" for p in problems if p['severity'] == 'error']


def preview(model):
    """The front and a corner view side by side."""
    import tempfile
    from ldraw import inspect_model
    from PIL import Image
    from ldraw_tools.common import library_path
    from ldraw_tools.document import parse_source, physical_context
    from ldraw_tools.external import cad_source, leocad_image, view_camera
    bounds = inspect_model(*physical_context(parse_source(model), library())).bounds
    board = Image.new('RGB', (1240, 640), '#e8edf1')
    with tempfile.TemporaryDirectory() as folder:
        source, parts, _ = cad_source(model, library_path(), folder)
        for i, view in enumerate(('front', 'home')):
            picture = Image.open(leocad_image(source, parts, f'{folder}/{view}.png', (600, 600), view_camera(bounds, view, (600, 600)))).convert('RGBA')
            board.paste(picture, (10 + 620 * i, 20), picture)
    board.quantize(64).save(model.with_suffix('.png'), optimize=True)


def sample(plan):
    """A plan that shows one piece in a dark red wall colour."""
    import tempfile
    name = plan.name.removesuffix('.plan.json')
    path = Path(tempfile.mkdtemp()) / 'sample.plan.json'
    path.write_text(json.dumps(dict(version=1, author=AUTHOR, license='CC-BY-NC', includes=[str(plan)], sections=[
        dict(name='sample.ldr', description=f'[AI-GENERATED] {name}', steps=[[dict(id='piece', ref=f'{name}.ldr', colour=320, at=[0, 0, 0])]])])))
    return path


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    chosen = [PIECES[n] for n in sys.argv[1:] or PIECES]
    with ThreadPoolExecutor(3) as pool:
        for piece, problems in zip(chosen, pool.map(write, chosen)):
            print(*(problems or [f'{piece.name}: {len(piece.items)} parts']), sep='\n')
