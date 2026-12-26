"""Regression cases for routing, failed-hold identity and exact delivery evidence."""
import json
import subprocess
from pathlib import Path

import pytest

from ldraw_tools import mujoco_review
from ldraw_tools.common import library_path
from ldraw_tools.finalize import finalize
from ldraw_tools.hold_board import _flatten
from ldraw_tools.report import summarize
from ldraw_tools.workflow import FINAL_VIEWS, review


def fixture_model(tmp_path):
    mat = '1 0 0 0 1 0 0 0 1'
    def section(name, title, placements):
        return [f'0 FILE {name}', f'0 {title}', f'0 Name: {name}', '0 Author: Test',
                '0 !LICENSE CC-BY-NC', '0 !LDRAW_ORG Model', *placements, '0 NOFILE']
    main = section('stands.ldr', '[AI-GENERATED] Plate stability', [
        f'1 7 0 0 0 {mat} 3070b.dat', f'1 7 100 0 0 {mat} 3024.dat',
        f'1 4 100 -8 0 {mat} beam.ldr', f'1 4 24 -8 0 {mat} beam.ldr'])
    child = section('beam.ldr', 'Repeated beam', ['0 // beam: long plate', f'1 16 0 0 0 {mat} 3623.dat'])
    path = tmp_path / 'ai-stands.mpd'
    path.write_bytes(('\r\n'.join(main + child) + '\r\n').encode())
    assert finalize(path)['checks_passed']
    return path


def test_repeated_plate_moves_in_only_one_instance(tmp_path, official):
    if not mujoco_review.tool_info()['path']:
        pytest.skip('Requires the installed checker')
    path = fixture_model(tmp_path)
    options = dict(renders=False, outdir=tmp_path / 'review')
    quick, status = review(path, official, library_path(), **options)
    assert status == 0 and quick['mujoco']['mode'] == 'interference'
    assert set((tmp_path / 'review/mujoco').iterdir()) == {tmp_path / 'review/mujoco/interference.json'}

    failure, status = review(path, official, library_path(), mujoco=True, **options)
    assert status == 1 and failure['failed_stage'] == 'mujoco.hold'
    board, = failure['mujoco']['boards']
    assert board['status'] == 'prepared' and '--force' in board['replay']
    mapping = json.loads(Path(board['movers']).read_text())
    part, = mapping['movers']
    assert part['id'] == '3/0' and part['displacement_mm'] > 2
    recipe = json.loads(Path(board['recipe']).read_text())
    highlights = [layer['select'] for p in recipe['panels'] for layer in p['layers'] if layer['layer'] == 'highlight']
    assert highlights == [f"line:{part['inspection_line']}"] * 2
    flat = Path(recipe['source']).read_text().splitlines()
    assert flat[part['inspection_line'] - 1].startswith('1 7 24.0 -8.0')
    assert sum(line.endswith('3623.dat') for line in flat) == 2

    before = path.read_bytes()
    path.write_bytes(before.replace(b'3070b.dat', b'3024.dat').replace(b'1 4 24 -8', b'1 4 0 -8'))
    fixed, status = review(path, official, library_path(), mujoco=True, **options)
    assert status == 0 and fixed['mujoco']['held_s'] >= 5 and not fixed['final_review_passed']
    assert summarize(fixed)['tell_user'] == '4 parts, no clashes, all checks passed.'
    assert Path(board['movers']).with_name('checked.mpd').read_bytes() == before


def test_mismatched_mover_is_not_rendered(tmp_path):
    model = fixture_model(tmp_path)
    with pytest.raises(ValueError, match='Could not map mover IDs'):
        _flatten(model, dict(reference_aliases={}, occurrences=[]), {'3/0': {}})


def test_final_requires_full_delivery_scope(tmp_path_factory, parts, subtests):
    cases = [dict(section='beam.ldr'), dict(draft=True),
                                             dict(renders=False), dict(views=['home'])]
    for bad_options in cases:
        with subtests.test(str(bad_options)):
            tmp_path = tmp_path_factory.mktemp('case')
            with pytest.raises(ValueError, match='--final requires'):
                review(fixture_model(tmp_path), parts, parts.path.parent, final=True, **bad_options)


def test_failed_final_cannot_reuse_success(tmp_path, official, monkeypatch):
    path = fixture_model(tmp_path)
    calls = []
    def checker(model, library, shadows, *, full, **kwargs):
        assert full and shadows
        calls.append(model.read_bytes())
        if len(calls) == 1:
            return dict(passed=True, failed_stage=None), [], None
        raise ValueError('checker has stopped')
    def render(model, lib, out, *, views, **kwargs):
        assert tuple(views) == FINAL_VIEWS
        out.mkdir()
        bom = out / 'leocad-bom.csv'
        bom.write_text('Part ID,Color Code,Quantity\n3070b.dat,7,1\n3024.dat,7,1\n3623.dat,4,2\n')
        return dict(bom=bom)
    monkeypatch.setattr(mujoco_review, 'run_check', checker)
    monkeypatch.setattr('ldraw_tools.workflow.render', render)
    first, status = review(path, official, library_path(), final=True)
    assert status == 0 and first['final_review_passed']
    second, status = review(path, official, library_path(), final=True)
    assert status == 2 and second['failed_stage'] == 'mujoco' and not second['final_review_passed']
    assert len(calls) == 2 and calls[0] == calls[1] == path.read_bytes()
    assert not (tmp_path / 'final-review/previews').exists()


def test_bad_checker_output_is_execution_failure(tmp_path_factory, monkeypatch, subtests):
    cases = [(None, 1), ('{}', 0),
        ('{"source":"ai-stands.mpd","pairs":[]}', 1)]
    for payload, code in cases:
        with subtests.test(str(payload)):
            tmp_path = tmp_path_factory.mktemp('case')
            model = fixture_model(tmp_path)
            def execute(args, cwd, **kw):
                assert '--shadow' not in args and args[1] == 'interference'
                if payload is not None:
                    (cwd / 'mujoco/interference.json').write_text(payload)
                return subprocess.CompletedProcess(args, code, '', 'test stderr')
            monkeypatch.setattr(subprocess, 'run', execute)
            with pytest.raises(ValueError):
                mujoco_review.run_check(model, tmp_path, [], full=False, timeout=1, tool=dict(path='/fake'))


def test_interference_to_full_gear_drive_repair(tmp_path, official):
    from ldraw_tools.common import ROOT
    if not mujoco_review.tool_info()['path']:
        pytest.skip('Requires the installed checker')
    plan = json.loads((ROOT / 'examples/gear-drive/construction.plan.json').read_text())
    path = tmp_path / 'gear.plan.json'
    path.write_text(json.dumps(plan))
    fast, status = review(path, official, library_path(), renders=False)
    assert status == 1 and fast['mujoco']['clashes'] == 2 and 'held_s' not in fast['mujoco']
    full, status = review(path, official, library_path(), mujoco=True, renders=False)
    assert status == 1 and full['mujoco']['failed_stage'] == 'interference'
    name, _, move = full['mujoco']['fixes'][0].removeprefix('move ').partition(' base (')
    assert move.endswith('by [0, 0, 10] LDU')
    section = next(s for s in plan['sections'] if s['name'] == name)
    base = next(p for step in section['steps'] for p in step if p['id'] == 'base')
    base['at'][2] += 10
    path.write_text(json.dumps(plan))
    fixed, status = review(path, official, library_path(), mujoco=True, renders=False)
    assert status == 0 and fixed['mujoco']['held_s'] >= 5


def test_board_failure_preserves_physics_failure(tmp_path, official, monkeypatch):
    if not mujoco_review.tool_info()['path']:
        pytest.skip('Requires the installed checker')
    def broken_board(*args, **kw):
        raise ValueError('mover mapping incomplete')
    monkeypatch.setattr('ldraw_tools.workflow.make_boards', broken_board)
    result, status = review(fixture_model(tmp_path), official, library_path(), mujoco=True)
    assert status == 1 and result['failed_stage'] == 'mujoco.hold'
    assert result['mujoco']['boards'] == [dict(status='failed', error='mover mapping incomplete')]
