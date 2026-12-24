"""The fill placement: walls, floors and tiled areas laid as real parts."""
import json
from pathlib import Path
import re

import pytest

from ldraw_tools.builder import BuildError, build_plan, load_plan
from ldraw_tools.fill import cells_of, joined, layout, owners
from ldraw_tools.geometry import analyze_geometry

ROOT = Path(__file__).resolve().parents[1]
SHAPES = {
    'storey with openings': dict({'with': 'bricks'}, size=[26, 9, 14], walls=1, holes=[
        dict(at=[3, 1, 0], size=[4, 6, 1]), dict(at=[11, 0, 0], size=[4, 7, 1]), dict(at=[19, 1, 0], size=[4, 6, 1])]),
    'thick walls with an inner wall': dict({'with': 'bricks'}, size=[28, 11, 16], walls=2, add=[dict(at=[18, 0, 7], size=[8, 11, 1])],
                                           holes=[dict(at=[10, 0, 0], size=[8, 9, 4]), dict(at=[20, 0, 7], size=[4, 7, 1])]),
    'floor with stairs': dict({'with': 'plates'}, size=[26, 2, 18], holes=[dict(at=[6, 0, 10], size=[6, 2, 4])]),
    'L-shaped floor': dict({'with': 'plates'}, size=[12, 2, 6], add=[dict(at=[0, 0, 6], size=[5, 2, 7])]),
    'solid block': dict({'with': 'bricks'}, size=[13, 4, 9]),
}


def lay(spec, start=0):
    return layout(json.dumps([spec, start], sort_keys=True))


def seams_in_line(below, above):
    """Studs where a seam lies right above another one."""
    return sum(below[a] != below[b] and above[a] != above[b] for a in below.keys() & above.keys()
               for b in ((a[0] + 1, a[1]), (a[0], a[1] + 1)) if b in below and b in above)


def test_a_fill_covers_its_area_in_one_bonded_group(subtests):
    for name, spec in SHAPES.items():
        with subtests.test(name):
            layers = [(layer, owners(parts), parts) for layer, parts in lay(spec)]
            assert {layer: set(own) for layer, own, _ in layers} == cells_of(spec)
            assert all(sum(w * d for *_, w, d in parts) == len(own) for _, own, parts in layers), 'parts overlap'
            groups = {}
            for _, own, _ in layers:
                groups = joined(own, groups)
            assert len(set(groups.values())) == 1, 'the top layer is not tied together'
            pairs = [seams_in_line(a, b) for (_, a, _), (_, b, _) in zip(layers, layers[1:])]
            assert sum(pairs) <= 2 * len(layers), pairs  # a lintel over an inner door may line up one course
            if 'holes' not in spec:  # another fill on top continues the bond
                assert seams_in_line(layers[-1][1], owners(lay(spec, len(layers))[0][1])) == 0


def fills(folder, *placements):
    path = folder / 'model.plan.json'
    path.write_text(json.dumps(dict(version=1, author='Tests', sections=[
        dict(name='model.ldr', description='Fills', steps=[[p] for p in placements])])))
    return load_plan(path)


def test_fills_build_as_named_parts_that_hold_together(official, tmp_path, subtests):
    readme = tmp_path / 'readme.plan.json'
    text = re.search(r'```json\n(.*?)```', (ROOT / 'examples/pieces/README.md').read_text(), re.S)[1]
    readme.write_text(text.replace('../../examples', str(ROOT / 'examples')))
    turned = fills(tmp_path, dict(id='base', colour=71, at=[0, 16, 0], fill={'with': 'plates', 'size': [24, 2, 12]}),
                   dict(id='wall', colour=14, at=[20, 0, 160], yaw=90, fill={'with': 'bricks', 'size': [6, 5, 2]}),
                   dict(id='bracket', ref='87087.dat', colour=0, at=[190, -24, 110], repeat=dict(count=4, step=[40, 0, 0])),
                   dict(id='skin', colour=4, at=[160, -4, 100], orient=dict(up='-Z'), fill={'with': 'plates', 'size': [10, 2, 4]}),
                   dict(id='lamp', ref='3005.dat', colour=4, on=dict(to='wall-4-0')))
    for name, plan in (('storey from the pieces page', load_plan(readme)), ('turned and sideways', turned)):
        with subtests.test(name):
            _, model, diagnostics = build_plan(plan, official)
            report = analyze_geometry(model, official, contacts='all')
            assert report['optimistic_component_count'] == 1
            assert not [d for d in [*diagnostics, *report['diagnostics']] if d['severity'] == 'error']


def test_a_wrong_fill_says_what_is_wrong(official, tmp_path, subtests):
    good = dict(id='wall', colour=4, at=[0, 0, 0], fill={'with': 'bricks', 'size': [8, 3, 2]})
    for name, change, message in (
            ('hole outside', dict(fill=dict(good['fill'], holes=[dict(at=[20, 0, 0], size=[2, 2, 2])])), 'meets nothing'),
            ('nothing left', dict(fill=dict(good['fill'], holes=[dict(at=[0, 0, 0], size=[8, 3, 2])])), 'leave nothing')):
        with subtests.test(name), pytest.raises(BuildError, match=message):
            build_plan(fills(tmp_path, dict(good, **change)), official)
