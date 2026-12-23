"""What each side of a model shows, measured from LeoCAD pictures."""
import pytest

from ldraw_tools.builder import build_plan
from ldraw_tools.exterior import survey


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


def test_parts_defined_inside_the_file_are_seen_too():
    seen = survey('examples/4915-tractor-unit/source.mpd')
    assert sum(any(seen.area(view, i) for view in seen.pictures) for i in range(len(seen.items))) > 20
