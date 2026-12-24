"""Building pieces: each fills a hole of whole studs and bricks, takes the wall colour and has no clash."""
from itertools import product
import json
from pathlib import Path
import re
import subprocess

import numpy as np

from ldraw import inspect_model
from ldraw_tools.appearance import body
from ldraw_tools.builder import build_plan, load_plan
from ldraw_tools.document import parse_source, physical_context

ROOT = Path(__file__).resolve().parents[1]
PLANS = sorted((ROOT / 'examples/pieces').glob('*.plan.json'))
SECTIONS = [(p, s['name'], s['description']) for p in PLANS for s in json.loads(p.read_text())['sections'] if 'Hole ' in s['description']]


def built(plan, section, parts, folder, title='One piece'):
    """The piece in a dark red wall colour, as scripts/building_pieces.py writes it."""
    path = folder / 'sample.plan.json'
    path.write_text(json.dumps(dict(version=1, author='Claude Opus 5.6', license='CC-BY-NC', includes=[str(plan)], sections=[
        dict(name='sample.ldr', description=title, steps=[[dict(id='piece', ref=section, colour=320, at=[0, 0, 0])]])])))
    text, _, diagnostics = build_plan(load_plan(path), parts)
    assert not [d for d in diagnostics if d['severity'] == 'error']
    return text


def test_pieces_rebuild_their_reviewed_models_without_clashes(official, tmp_path, subtests):
    names = [p.name.removesuffix('.plan.json') for p in PLANS]
    assert set(names) >= {'arched-window', 'shop-window', 'entrance', 'bay-window', 'cornice', 'pediment'}
    for plan, name in zip(PLANS, names):
        with subtests.test(name):
            text = built(plan, f'{name}.ldr', official, tmp_path, f'[AI-GENERATED] {name}')
            assert text.encode() == plan.with_name(f'{name}.mpd').read_bytes()
    # One clash check of all pieces, far apart.
    street = tmp_path / 'street.plan.json'
    street.write_text(json.dumps(dict(version=1, author='Tests', includes=[str(p) for p in PLANS], sections=[
        dict(name='street.ldr', description='Every piece', steps=[[
            dict(id=name, ref=f'{name}.ldr', colour=320, at=[2000 * n, 0, 0]) for n, name in enumerate(names)]])])))
    model = tmp_path / 'street.mpd'
    model.write_text(build_plan(load_plan(street), official)[0])
    done = subprocess.run([ROOT / 'bin/ldraw-mujoco', 'interference', model, '--library', ROOT / 'data/ldraw', '--report', tmp_path / 'clashes.json'],
                          capture_output=True, text=True)
    assert done.returncode == 0, done.stdout + done.stderr


def test_pieces_fill_the_holes_they_declare(official, tmp_path_factory, subtests):
    for plan, name, description in SECTIONS:
        with subtests.test(name):
            tmp_path = tmp_path_factory.mktemp('case')
            width, height = map(int, re.search(r'Hole (\d+) studs x (\d+) bricks', description).groups())
            path = tmp_path / 'sample.mpd'
            path.write_text(built(plan, name, official, tmp_path))
            model, parts = physical_context(parse_source(path), official)
            front, wall, colours = set(), set(), set()
            for item in inspect_model(model, parts).occurrences:
                low, high = body(item)[1:]
                matrix, at = np.array(item.occurrence.matrix.rows, float), item.occurrence.position
                corners = np.array(list(product(*zip(low, high)))) @ matrix.T + [at.x, at.y, at.z]
                (x0, y0, z0), (x1, y1, z1) = corners.min(axis=0), corners.max(axis=0)
                cells = {(x, p) for x in range(-3, width + 3) for p in range(-3, 3 * height + 12) if x0 <= 20 * x + 10 <= x1 and y0 <= -8 * p - 4 <= y1}
                front |= cells
                wall |= cells if z0 < 10 < z1 else set()
                colours.add(item.occurrence.colour.code)
            hole = {(x, p) for x in range(width) for p in range(3 * height)}
            past_corner = {(-1, p) for p in range(3 * height)} if name == 'cornice-end.ldr' else set()
            assert not hole - front, 'the hole stays open'
            assert not wall - hole - past_corner, 'the piece runs into the wall around it'
            assert 320 in colours or name.startswith('cornice'), 'nothing takes the colour of the wall'
