"""Design suggestions are read-only and preserve the occupied sites of every copy."""
from collections import Counter
import json
import subprocess
import sys
from types import SimpleNamespace

import numpy as np
import pytest
from ldraw import Model, Piece, Vector

from ldraw_tools.builder import build_plan, rotation
from ldraw_tools.common import ROOT, jsonable
from ldraw_tools.design_lint import adjacent_pairs, lint
from ldraw_tools.geometry import profiles


def row(id, ref, at, colour=4, **options):
    return dict(id=id, ref=ref + '.dat', at=at, colour=colour, **options)


def section(steps, name='deck.ldr'):
    return dict(name=name, description='Test deck', steps=steps)


def plan_file(path, *sections, **options):
    path.write_text(json.dumps(dict(author='Tests', version=1, sections=sections, **options)))
    return path


def deck(code='3023b', height=8, split=False, colour=4):
    base = [row('support', '3003', [0, 0, 0])]
    if split:
        base = [row('left', '3004', [0, 0, -10]), row('right', '3004', [0, 0, 10])]
    return section([base, [row('front', code, [0, -height, -10], colour),
                           row('rear', code, [0, -height, 10], colour)]])


def cap(report):
    assert report['validation']['checks_passed']
    return next(c for c in report['candidates'] if c['placements'][0].get('id') == 'front')


def test_full_edges_and_local_transform_without_library():
    # A 1x1 and a sideways 1x2 extend along the short part's local Z axis.
    orient = rotation('x', 90)
    def pairs(delta):
        pieces = [Piece.place('3024.dat', matrix=orient, position=Vector(0, 0, 0)),
                  Piece.place('3023b.dat', matrix=orient * rotation('y', 90),
                              position=orient * Vector(0, 0, delta))]
        model = Model.from_pieces(pieces, name='panel.ldr')
        members = {i: SimpleNamespace(occurrence=o) for i, o in enumerate(model.iter_occurrences())}
        return list(adjacent_pairs(members, profiles(), Counter()))
    target = pairs(30)[0][2]
    assert target['ref'] == '3623.dat'
    np.testing.assert_allclose(target['at'], jsonable(orient * Vector(0, 0, 20)))
    np.testing.assert_allclose(np.abs(np.array(target['matrix'])[:, 0]), [0, 1, 0])
    assert not pairs(30.01) and not pairs(29)


@pytest.mark.parametrize('code,height,replacement', [
    ('3023b', 8, '3022'), ('3004', 24, '3003'), ('3069b', 8, '3068b')])
def test_shared_support_three_families(tmp_path, official, code, height, replacement):
    path = plan_file(tmp_path / 'deck.json', deck(code, height))
    before = path.read_bytes()
    report = lint(path, official)
    assert path.read_bytes() == before and list(tmp_path.iterdir()) == [path]
    assert report['physical_validity'] == 'not_proven' and report['part_colour_availability'] == 'unknown'
    candidate = cap(report)
    assert candidate['status'] == 'accepted'
    assert [r['pointer'] for r in candidate['placements']] == ['/sections/0/steps/1/0', '/sections/0/steps/1/1']
    assert candidate['replacement'] == dict(id='front', ref=replacement+'.dat', at=[0,-height,0],
                                            matrix=np.eye(3).tolist(), colour=4)
    evidence = candidate['evidence'][0]
    assert evidence['occupied_sites_before'] == evidence['occupied_sites_after'] == 4
    assert evidence['gained_sites'] == evidence['lost_sites'] == 0
    if code == '3023b':
        assert evidence['potential_before'] == 4 and evidence['potential_after'] == 0


def test_separate_supports_and_validation_errors(tmp_path, official):
    original = deck(split=True)
    path = plan_file(tmp_path / 'deck.json', original)
    candidate = cap(lint(path, official))
    assert (candidate['status'], candidate['reason']) == ('rejected', 'joins_observed_components')
    assert candidate['evidence'][0]['boundary'] == 'joins_observed_components'
    assert candidate['evidence'][0]['occupied_sites_after'] == 4
    original['steps'][1][1]['at'] = [0,-8,-9]
    report = lint(plan_file(path, original), official)
    assert not report['candidates'] and not report['validation']['checks_passed']
    assert any(d['code'] == 'assembly.body_overlap' for d in report['validation']['diagnostics'])


def test_include_shared_instances_and_inherited_colour(tmp_path, official):
    module = deck(colour=16)
    child = plan_file(tmp_path / 'child.json', module)
    mounts = [dict(id='first', ref='deck.ldr', colour=4, at=[0,0,0]),
              dict(id='second', ref='deck.ldr', colour=1, at=[100,10,20],
                   matrix=rotation('z', 90).rows)]
    main = section([mounts], name='main.ldr')
    path = plan_file(tmp_path / 'main.json', main, includes=['child.json'])
    report = lint(path, official)
    assert report == lint(path, official, reference=True)
    candidate = cap(report)
    assert candidate['status'] == 'accepted' and candidate['affected_copies'] == 2
    assert candidate['effective_colours'] == [1,4] and candidate['replacement']['colour'] == 16
    assert all(r['file'] == str(child) for r in candidate['placements'])
    assert len(candidate['evidence']) == 2
    module['steps'][1][1]['colour'] = 4
    plan_file(child, module)
    assert cap(lint(path, official))['reason'] == 'different_colour_bindings'


def test_cross_section_step_and_protected_plan_sources(tmp_path, official):
    path = tmp_path / 'deck.json'
    module = deck()
    module['steps'].append([module['steps'][1].pop()])
    assert cap(lint(plan_file(path, module), official))['reason'] == 'different_build_steps'
    module = deck()
    module['steps'].append([dict(id='above', ref='3024.dat', colour=4, on='front', offset_studs=[0.5, 0])])
    assert cap(lint(plan_file(path, module), official))['reason'] == 'dependent_placement_context'
    module = deck()
    module['steps'][1] = [dict(module['steps'][1][0], repeat=dict(count=2, step=[0,0,20]))]
    assert lint(plan_file(path, module), official)['reasons'] == {'derived_placement': 1}
    separate = section([[row('single', '3023b', [0,-8,0])]], name='one.ldr')
    main = section([[row('base','3003',[0,0,0]),
                     dict(id='a',ref='one.ldr',colour=4,at=[0,0,-10]),
                     dict(id='b',ref='one.ldr',colour=4,at=[0,0,10])]])
    report = lint(plan_file(path, main, separate), official)
    assert report['validation']['checks_passed'] and report['candidates'] == []


def test_nonplain_parts_excluded(tmp_path, official):
    candidate = deck('98283', 24)
    report = lint(plan_file(tmp_path/'deck.json', candidate), official)
    assert report['validation']['checks_passed'] and report['candidates'] == []


def test_missing_shadow_is_unassessed(tmp_path, official):
    from ldraw import Parts
    path = plan_file(tmp_path/'deck.json', deck())
    candidate = cap(lint(path, Parts(official.path)))
    assert candidate['status'] == 'unassessed'
    assert candidate['reason'] == 'incomplete_member_connectors'


def test_mpd_lines_report_and_cli_read_only(tmp_path, official, monkeypatch):
    from ldraw_tools.builder import load_plan
    path = plan_file(tmp_path / 'deck.json', deck())
    text, _, _ = build_plan(load_plan(path), official)
    assembly = tmp_path / 'source.mpd'
    assembly.write_bytes(text.encode())
    report_path = tmp_path / 'report.json'
    monkeypatch.setenv('LDRAW_AGENT_TRACE', str(assembly))
    cmd = [sys.executable, '-m', 'ldraw_tools.cli', 'lint', str(assembly)]
    run = subprocess.run([*cmd, '--report', str(report_path)], cwd=ROOT, capture_output=True, text=True)
    assert run.returncode == 0, run.stdout
    report = json.loads(run.stdout)
    assert report == json.loads(report_path.read_bytes())
    candidate, = report['candidates']
    assert candidate['status'] == 'accepted'
    for loc in candidate['placements']:
        assert str(assembly) == loc['file'] and text.splitlines()[loc['line']-1].endswith('3023b.dat')
    link = tmp_path / 'alias.json'
    link.symlink_to(assembly)
    for destination in [assembly, link]:
        run = subprocess.run([*cmd, '--report', str(destination)], cwd=ROOT, capture_output=True)
        assert run.returncode == 2 and assembly.read_bytes() == text.encode()
    assert lint(assembly, official) == lint(assembly, official)


def test_second_copy_has_unexplained_material_overlap(tmp_path, official):
    module = deck('3069b')
    carrier = section([[dict(id='inner', ref='deck.ldr', colour=16, at=[0,0,0])]], 'carrier.ldr')
    main = section([[
        dict(id='one', ref='carrier.ldr', colour=4, at=[0,0,0]),
        dict(id='two', ref='carrier.ldr', colour=4, at=[100,0,0]),
        row('round-plate', '4073', [100,-15,0]),
    ]], 'main.ldr')
    path = plan_file(tmp_path/'main.json', main, carrier, module)
    report = lint(path, official)
    assert report == lint(path, official, reference=True)
    candidate = cap(report)
    assert candidate['affected_copies'] == 2 and candidate['status'] == 'conditional'
    assert candidate['caveats'] == ['existing_overlap_requires_review']
    first, second = candidate['evidence']
    assert 'collisions' not in first
    hit, = second['collisions']
    assert hit['peer_path'] == (2,) and hit['before'] and hit['after']['status'] == 'review_oriented_bounds'


def test_budget_does_not_hide_unassessed_candidates(tmp_path, official):
    module = deck()
    module['steps'][0].append(row('another-base', '3003', [100,0,0]))
    module['steps'][1].extend([row('a','3023b',[100,-8,-10]), row('b','3023b',[100,-8,10])])
    report = lint(plan_file(tmp_path/'deck.json', module), official, max_candidates=1)
    assert report['budget_exhausted'] and report['counts'] == dict(accepted=1, conditional=0, rejected=0, unassessed=1)
    assert report['reasons']['assessment_budget'] == 1


@pytest.mark.parametrize("reference", [False, True])
def test_changed_contact_on_same_peer_is_rejected(tmp_path, official, monkeypatch, reference):
    # Drop one matched site in the trial, downstream of both spatial queries.
    from ldraw import inspection
    match = inspection._paired_contacts
    def contacts(first, second, **options):
        found = match(first, second, **options)
        if any(o.occurrence.source_model.name == 'lint-preview.ldr' for o in (first, second)):
            next(found, None)
        yield from found
    monkeypatch.setattr(inspection, '_paired_contacts', contacts)
    candidate = cap(lint(plan_file(tmp_path/'deck.json', deck()), official, reference=reference))
    assert candidate['status'] == 'rejected' and candidate['reason'] == 'occupied_sites_changed'
    assert candidate['evidence'][0]['lost_sites'] == 1


def test_an_absent_catalogue_part_is_unassessed(tmp_path, official, monkeypatch):
    find = official.find_part
    def available(*args, **kwargs):
        if kwargs.get('code') == '3022':
            return None
        return find(*args, **kwargs)
    monkeypatch.setattr(official, 'find_part', available)
    assert cap(lint(plan_file(tmp_path/'deck.json', deck()), official))['reason'] == 'no_library_replacement'


def test_synthetic_catalogue_merges_without_external_library(parts, tmp_path):
    from ldraw import Parts
    shadows = tmp_path / 'shadow'
    (shadows / 'parts').mkdir(parents=True)
    for code, xs in [('3001', [-30,-10,10,30]), ('3003', [-10,10])]:
        lines = ['0 !LDCAD SNAP_CLEAR']
        for x in xs:
            for z in (-10,10):
                for gender, y in [('M', 0), ('F', 24)]:
                    lines.append(f'0 !LDCAD SNAP_CYL [id={gender}_{x}_{z}] [gender={gender}] '
                                 f'[secs=R 6 4] [pos={x} {y} {z}]')
        (shadows / 'parts' / (code+'.dat')).write_text('\n'.join(lines))
    catalog = Parts(parts.path)
    catalog.add_connection_shadow(shadows)
    pieces = [row('front','3003',[-20,-24,0]), row('rear','3003',[20,-24,0])]
    for base, expected in [([row('support','3001',[0,0,0])], 'accepted'),
                           ([row('left','3003',[-20,0,0]), row('right','3003',[20,0,0])], 'rejected')]:
        candidate = cap(lint(plan_file(tmp_path/'deck.json', section([base, pieces])), catalog))
        assert candidate['status'] == expected
        assert candidate['replacement']['ref'] == '3001.dat'


def test_direct_colour_in_one_copy_does_not_hide_the_other(tmp_path, official):
    from conftest import mpd, ref
    root = mpd(ref('deck.ldr') + '\n' + ref('deck.ldr', colour='0x2FA0210', position='100 0 0'))
    child = mpd('\n'.join([ref('3003.dat'), '0 STEP', ref('3023b.dat', colour=16, position='0 -8 -10'),
                           ref('3023b.dat', colour=16, position='0 -8 10')]), 'deck.ldr')
    path = tmp_path / 'deck.mpd'
    path.write_text(root + child)
    report = lint(path, official)
    assert report['validation']['checks_passed']
    candidate, = report['candidates']
    assert candidate['status'] == 'unassessed' and candidate['reason'] == 'unknown_colour_definition'
    assert set(candidate['effective_colours']) == {4, '0x2FA0210'}


def test_preserve_authored_palette(tmp_path, official):
    module = deck(colour='@colours.Red')
    path = plan_file(tmp_path/'deck.json', module)
    assert cap(lint(path, official))['replacement']['colour'] == '@colours.Red'
    module['steps'][1][1]['colour'] = 4
    candidate = cap(lint(plan_file(path, module), official))
    assert candidate['status'] == 'rejected' and candidate['reason'] == 'different_palette_bindings'


@pytest.mark.parametrize('boundary,reason', [
    ('0 ROTSTEP 0 90 0 REL', 'different_build_steps'),
    ('0 !LDCAD GROUP_DEF [topLevel=true] [LID=0] [name=Roof]', 'authoring_group_metadata'),
])
def test_ldraw_step_and_group_boundaries(tmp_path, official, boundary, reason):
    from conftest import ref
    path = tmp_path / 'roof.ldr'
    path.write_text('\n'.join(['0 Roof', '0 Author: Tests', ref('3003.dat'), '0 STEP',
                               ref('3023b.dat', position='0 -8 -10'), boundary,
                               ref('3023b.dat', position='0 -8 10')]))
    report = lint(path, official)
    assert report['validation']['checks_passed']
    candidate, = report['candidates']
    assert [loc['line'] for loc in candidate['placements']] == [5, 7]
    assert candidate['reason'] == reason and candidate['status'] != 'accepted'


@pytest.mark.parametrize('angle,later,reason', [
    (0, False, 'occupied_sites_preserved'), (90, False, 'occupied_sites_preserved'),
    (90, True, 'separate_assemblies_at_build_step')])
def test_bridge_above_and_step_boundary(tmp_path, official, angle, later, reason):
    members = [row('front', '3023b', [0,0,-10]), row('back', '3023b', [0,0,10])]
    upper = [row('bridge', '3003', [0,-24,0])]
    child = section([members, upper] if later else [members + upper])
    root = section([[dict(id='module', ref='deck.ldr', colour=4, at=[40,80,40],
                          matrix=rotation('z', angle).rows)]], 'root.ldr')
    path = plan_file(tmp_path/'deck.json', root, child)
    report = lint(path, official)
    assert report == lint(path, official, reference=True)
    candidate = cap(report)
    assert candidate['reason'] == reason
    assert candidate['status'] == ('rejected' if later else 'accepted')
    assert len(candidate['evidence'][0]['sites']) == 4


def test_long_brick_confidence_downgrade_is_a_suggestion(tmp_path, official):
    base = [row('base', '3008', [0,0,0])]
    members = [row('front', '3010', [-40,-24,0]), row('back', '3010', [40,-24,0])]
    path = plan_file(tmp_path/'wall.json', section([base, members]))
    report = lint(path, official)
    assert report == lint(path, official, reference=True)
    candidate = cap(report)
    assert candidate['status'] == 'conditional' and 'weaker_contact_evidence' in candidate['caveats']
    sites = candidate['evidence'][0]['sites']
    assert len(sites) == 8
    for site in sites:
        a, b = site['before_endpoints'], site['after_endpoints']
        assert a['peer'] == b['peer']
        assert a['member']['position'] == b['member']['position']
        assert a['member']['axis'] == b['member']['axis']
        assert site['before'] == 'confirmed' and site['after'] == 'potential'
        assert a['member']['confidence'] > b['member']['confidence']


def test_unlisted_baseplate_stud_and_existing_envelope(tmp_path, official):
    members = [row('front', '3070b', [-10,-8,-10]), row('back', '3070b', [10,-8,-10])]
    path = plan_file(tmp_path/'paving.json', section([[row('base', '3811', [0,0,0])], members]))
    report = lint(path, official)
    assert report == lint(path, official, reference=True)
    candidate = cap(report)
    assert candidate['status'] == 'conditional'
    assert 'existing_overlap_requires_review' in candidate['caveats']
    assert len(candidate['evidence'][0]['sites']) == 2
    assert all(site['peer_path'] == (0,) for site in candidate['evidence'][0]['sites'])


def test_same_peer_different_pose_and_gained_site():
    from ldraw_tools.design_lint import compare_sites
    endpoint = dict(kind='stud', role='male', position=[0, 0, 0], axis=[0, -1, 0], confidence=1.0)
    seat = dict(grade='confirmed', peer=endpoint, member=dict(endpoint, role='female', kind='stud_receptacle'))
    before = {(3, 'A'): seat}
    for change in (dict(position=[0.1, 0, 0]), dict(axis=[0, 1, 0])):
        after = {(3, 'A'): dict(seat, member=dict(seat['member'], **change))}
        assert compare_sites(before, after, {3:(3,)}, dict(caveats=[])) == 'occupied_pose_changed'
    assert compare_sites(before, {**before, (3, 'B'): seat}, {3:(3,)}, dict(caveats=[])) == 'occupied_sites_changed'


@pytest.mark.parametrize('status,old_depth,new_depth,end,expected', [
    ('review_oriented_bounds', 1, 1, 2, 'existing_overlap_requires_review'),
    ('review_oriented_bounds', 1, 1, 3, 'new_or_increased_collision_envelope'),
    ('review_oriented_bounds', 1, 2, 2, 'new_or_increased_collision_envelope'),
    ('rectangular_body_overlap', None, 1, 2, 'replacement_body_overlap'),
    ('rectangular_body_overlap', 1, 2, 2, 'changed_body_overlap_requires_review'),
    ('rectangular_body_overlap', 1, 1, 2, 'existing_overlap_requires_review'),
    ('rectangular_body_overlap', 1, 1, 3, 'changed_body_overlap_requires_review'),
])
def test_compare_overlap_depth_and_combined_footprint(status, old_depth, new_depth, end, expected):
    from ldraw_tools.design_lint import classify_overlap
    def box(lo, hi):
        return SimpleNamespace(bounds=SimpleNamespace(min=Vector(lo,0,0), max=Vector(hi,1,1)))
    def hit(depth):
        return dict(status=status, instances=[0,2], oriented_penetration=depth, body_penetration=depth)
    index = SimpleNamespace(original={0:box(0,1), 1:box(1,2), 2:box(0,3)},
                            original_hit=lambda *_: hit(old_depth) if old_depth is not None else None)
    comparison, originals = classify_overlap(index, hit(new_depth), {0:(0,1)}, {0:box(0,end)}, {})
    assert comparison == expected
    assert len(originals) == (0 if old_depth is None else 2)


def test_new_competing_engagement_blocks_suggestion(tmp_path, official, monkeypatch):
    from ldraw import inspection
    match = inspection._paired_contacts

    def contacts(first, second, **options):
        for contact in match(first, second, **options):
            yield contact
            if any(o.occurrence.source_model.name == 'lint-preview.ldr' for o in (first, second)):
                yield contact

    monkeypatch.setattr(inspection, '_paired_contacts', contacts)
    path = plan_file(tmp_path/'deck.json', deck())
    candidate = cap(lint(path, official))
    assert candidate == cap(lint(path, official, reference=True))
    assert candidate['status'] == 'rejected' and candidate['reason'] == 'new_competing_engagement'
    assert 'action' not in candidate
