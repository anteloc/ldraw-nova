"""What each side of a model shows, measured from LeoCAD pictures."""
import pytest

from ldraw_tools.builder import build_plan
from ldraw_tools.exterior import measure, survey


def model(tmp_path, official, *placements):
    entries = [dict(id=f'p{i}', ref=f'{code}.dat', colour=colour, at=at) for i, (code, colour, at) in enumerate(placements)]
    text, _, diagnostics = build_plan(dict(version=1, author='Test', sections=[
        dict(name='scene.ldr', description='Scene', steps=[entries])]), official)
    assert not [d for d in diagnostics if d['severity'] == 'error']
    path = tmp_path / 'scene.mpd'
    path.write_text(text)
    return path


def test_a_view_shows_only_what_nothing_hides(tmp_path, official):
    path = model(tmp_path, official, ('3010', 4, [0, 0, 0]), ('3010', 1, [0, 0, 20]))
    seen = survey(path, views=['front', 'back', 'top'])
    assert seen.area('front', 0) == pytest.approx(80 * 24, rel=0.1)
    assert seen.area('front', 1) == 0
    assert seen.area('back', 1) == pytest.approx(80 * 24, rel=0.1)
    assert seen.area('top', 0) == pytest.approx(seen.area('top', 1), rel=0.05)


def test_depth_and_flatness_of_a_front(tmp_path, official):
    flat = model(tmp_path, official, ('3010', 15, [0, 0, 0]), ('3010', 15, [80, 0, 0]))
    assert measure(flat)['front']['flatness'] == pytest.approx(1)
    stepped = model(tmp_path, official, ('3010', 15, [0, 0, 0]), ('3010', 15, [80, 0, 20]))
    front = measure(stepped)['front']
    assert front['flatness'] == pytest.approx(0.5, abs=0.05) and front['levels'] == 2


def test_bare_studs_are_those_seen_from_above(tmp_path, official):
    path = model(tmp_path, official, ('3020', 2, [0, 0, 0]), ('3068b', 15, [20, -8, 0]))
    assert measure(path)['bare_studs'] == 4


def test_variety_counts_visible_moulds_only(tmp_path, official):
    hidden = [('3003', 4, [0, 0, 0]), *[('3001', 15, at) for at in ([0, 0, 40], [0, 0, -40], [0, -24, 0], [0, -24, 40], [0, -24, -40],
                                                                  [60, 0, 0], [-60, 0, 0])]]
    assert measure(model(tmp_path, official, *hidden))['moulds'] == 1


def test_parts_defined_inside_the_file_are_measured_too():
    result = measure('examples/4915-tractor-unit/source.mpd')
    assert result['visible_parts'] > 20 and 0 < result['front']['flatness'] < 1
