"""Connector placement: orient, on {to, face, stud, socket, roll}, grids and facts.

The parrot head regression replaces two hand-derived SNOT placements (their
matrices and stud - R * socket origins) with connector seats and requires the
same MPD bytes.
"""
import copy
import json
from pathlib import Path

import jsonschema
import numpy as np
import pytest

from ldraw_tools.builder import build_plan, check_schema, load_plan
from ldraw_tools.placement import facts, orient
from ldraw_tools.report import schema_diagnostic

ROOT = Path(__file__).resolve().parents[1]


def placement(plan, identity):
    return next(e for s in plan['sections'] for step in s['steps'] for e in step if e['id'] == identity)


def test_orient_points_studs_and_keeps_x_when_possible():
    forward = orient('-Z')
    assert np.allclose(forward @ [0, -1, 0], [0, 0, -1]) and np.allclose(forward @ [1, 0, 0], [1, 0, 0])
    side = orient('+X')
    assert np.allclose(side @ [0, -1, 0], [1, 0, 0]) and np.allclose(side @ [1, 0, 0], [0, 0, 1])
    assert np.isclose(np.linalg.det(orient('+X', '-Y')), 1)
    with pytest.raises(ValueError, match='parallel'):
        orient('up', 'down')


def test_part_facts_group_studs_and_sockets_by_face(official):
    side = facts(official, '87087')
    assert side['studs'] == {'-Y': [[0.0, 0.0, 0.0]], '-Z': [[0.0, 10.0, -10.0]]}
    assert side['sockets'] == {'+Y': [[0.0, 24.0, 0.0]]}
    assert side['origin'] == 'at the body top, centred' and side['body']['size'] == [20.0, 24.0, 20.0]


def test_round_plate_has_its_stud_and_socket(official):
    # 6141's shadow data puts the stud on a step and makes the socket 5 LDU deep.
    data = facts(official, '6141')
    assert data['studs'] == {'-Y': [[0, 0, 0]]}
    assert data['sockets'] == {'+Y': [[0, 8, 0]]}
    assert 'pin_hole female' not in data.get('other_connectors', {})


@pytest.mark.parametrize('code, sockets', [('60593', 3), ('59900', 1), ('4032a', 5), ('3062b', 1), ('3001', 11)])
def test_parts_with_deep_sockets_can_be_seated(official, code, sockets):
    assert len(facts(official, code)['sockets']['+Y']) == sockets


def test_the_hole_in_an_open_stud_is_not_a_socket(official):
    assert not facts(official, '24201')['sockets']  # Slope Brick Curved 2 x 1 Inverted: smooth underneath
    assert list(facts(official, '3062b')['sockets']) == ['+Y']


@pytest.mark.parametrize('code,rise', [('15068', 0), ('6005', 0), ('11477', 0)])
def test_the_default_socket_is_the_outermost(official, code, rise):
    """A curved slope or an arch also has sockets higher up inside; it stands on its lowest ones."""
    def seated(**choice):
        plan = dict(version=1, author='Test', sections=[dict(name='seat.ldr', description='Seat', steps=[[
            dict(id='base', ref='3031.dat', colour=4, at=[0, 0, 0]),
            dict(id='part', ref=f'{code}.dat', colour=15, on=dict(to='base', stud=5, **choice))]])])
        _, model, diagnostics = build_plan(plan, official)
        assert not [d for d in diagnostics if d['severity'] == 'error']
        return list(model.iter_occurrences())[-1].position.y
    height = max(s[1] for s in facts(official, code)['sockets']['+Y'])
    assert seated() == -height + rise
    assert seated(socket=0) > seated()  # An explicit index still means the listed order.


def test_technic_pin_holes_are_not_sockets(official):
    data = facts(official, '3701')
    assert set(data['sockets']) == {'+Y'}
    assert any('pin_hole' in run for run in data['technic_ports'].values())


def test_a_stack_of_round_plates_seats_and_connects(official):
    from ldraw_tools.geometry import analyze_geometry
    plan = dict(version=1, author='Test', sections=[dict(name='a.ldr', description='A', steps=[[
        dict(id='base', ref='3024.dat', colour=4, at=[0, 0, 0])], [
        dict(id='low', ref='6141.dat', colour=4, on=dict(to='base'))], [
        dict(id='high', ref='6141.dat', colour=4, on=dict(to='low'))]])])
    _, model, diagnostics = build_plan(plan, official)
    assert not diagnostics
    assert [[p.position.x, p.position.y, p.position.z] for p in model.pieces] == [[0, 0, 0], [0, -8, 0], [0, -16, 0]]
    assert analyze_geometry(model, official, contacts='all')['optimistic_component_count'] == 1


def test_connector_seats_reproduce_hand_derived_parrot_snot(official):
    source = load_plan(ROOT / 'examples/parrot/head.plan.json')
    expected, _, _ = build_plan(source, official)
    seated = copy.deepcopy(source)
    for identity, face in (('beak-lower-jumper', '+X'), ('rear-plate', '-X')):
        entry = placement(seated, identity)
        entry.pop('at'), entry.pop('matrix')
        entry['on'] = {'to': 'core-left', 'face': face, 'stud': 1, 'socket': 0, 'roll': -90}
    context = {}
    text, _, diagnostics = build_plan(seated, official, context=context)
    assert text == expected
    assert not [d for d in diagnostics if d['severity'] == 'error']
    seats = {s['placement']: s for s in context['seats']}
    assert seats['beak-lower-jumper']['mated'] == 1 and seats['beak-lower-jumper']['stud'] == [20.0, -10.0, -10.0]


def test_seat_on_a_part_inside_a_module_and_explicit_orient(official):
    plan = dict(version=1, author='Test', sections=[
        dict(name='scene.ldr', description='Scene', steps=[[
            dict(id='core', ref='core.ldr', colour=4, at=[100, 0, 0], yaw=90)], [
            dict(id='tile', ref='3070b.dat', colour=15, on=dict(to='core/side', face='-Z'))]]),
        dict(name='core.ldr', description='Core', steps=[[dict(id='side', ref='87087.dat', colour=16, at=[0, 0, 0])]])])
    _, model, diagnostics = build_plan(plan, official)
    assert not [d for d in diagnostics if d['severity'] == 'error']
    tile = model.pieces[1]
    # yaw 90 turns the brick's -Z face toward -X; the tile sits outside it.
    assert np.allclose([tile.position.x, tile.position.y, tile.position.z], [82, 10, 0])
    assert np.allclose(np.array(tile.matrix.rows) @ [0, -1, 0], [-1, 0, 0])
    wrong = copy.deepcopy(plan)
    wrong['sections'][0]['steps'][1][0]['orient'] = {'up': '+X'}
    with pytest.raises(ValueError, match='socket must face the stud'):
        build_plan(wrong, official)


def test_missing_face_lists_available_faces(official):
    plan = dict(version=1, author='Test', sections=[dict(name='a.ldr', description='A', steps=[[
        dict(id='brick', ref='3001.dat', colour=4, at=[0, 0, 0])], [
        dict(id='tile', ref='3070b.dat', colour=15, on=dict(to='brick', face='+X'))]])])
    with pytest.raises(ValueError, match=r'no studs facing \+X; studs by face: -Y: 8'):
        build_plan(plan, official)


def test_grid_repeat_ids_and_offsets(parts):
    plan = dict(version=1, author='Test', sections=[dict(name='a.ldr', description='A', steps=[[
        dict(id='tile', ref='3022.dat', colour=4, at=[0, 0, 0],
             repeat=dict(count=[2, 3], step=[[40, 0, 0], [0, 0, 40]]))]])])
    _, model, _ = build_plan(plan, parts)
    positions = sorted((p.position.x, p.position.z) for p in model.pieces)
    assert positions == [(x, z) for x in (0, 40) for z in (0, 40, 80)]
    bad = copy.deepcopy(plan)
    bad['sections'][0]['steps'][0][0]['repeat']['step'] = [40, 0, 0]
    with pytest.raises(ValueError, match='two step vectors'):
        build_plan(bad, parts)


def test_schema_failure_explains_mixed_modes_with_pointer():
    plan = dict(version=1, author='Test', sections=[dict(name='a.ldr', description='A', steps=[[
        dict(id='x', ref='3001.dat', colour=4, at=[0, 0, 0], on='base')]])])
    with pytest.raises(jsonschema.ValidationError) as caught:
        check_schema(plan)
    diagnostic = schema_diagnostic(caught.value, 'plan.json')
    assert diagnostic['pointer'] == '/sections/0/steps/0/0'
    assert 'mixes position modes at, on' in diagnostic['message'] and len(json.dumps(diagnostic)) < 600


def test_default_roll_covers_the_most_studs_and_face_defaults_to_top(official):
    plan = dict(version=1, author='Test', sections=[dict(name='a.ldr', description='A', steps=[[
        dict(id='core', ref='30414.dat', colour=71, at=[0, -24, 0], yaw=90)], [
        dict(id='panel', ref='3710.dat', colour=15, on=dict(to='core', face='-Z', stud=0, socket=0)),
        dict(id='cap', ref='3710.dat', colour=4, on=dict(to='core'))]])])
    context = {}
    _, model, diagnostics = build_plan(plan, official, context=context)
    assert not [d for d in diagnostics if d['severity'] == 'error']
    seats = {s['placement']: s for s in context['seats']}
    assert seats['panel']['mated'] == 4 and seats['panel']['stud_face'] == '-Z'
    assert seats['cap']['mated'] == 4 and seats['cap']['stud_face'] == '-Y'


def test_default_roll_follows_a_support_that_stands_at_an_angle(official):
    """Without a roll, a brick on an angled wall lies along that wall; on a single stud it stays square to the grid."""
    plan = dict(version=1, author='Test', sections=[dict(name='a.ldr', description='A', steps=[[
        dict(id='wall', ref='3009.dat', colour=71, at=[0, 0, 0], yaw=36.87),
        dict(id='post', ref='3005.dat', colour=71, at=[200, 0, 0], yaw=36.87)], [
        dict(id='course', ref='3009.dat', colour=15, on=dict(to='wall')),
        dict(id='tile', ref='3710.dat', colour=15, on=dict(to='post')),
        dict(id='below', ref='3009.dat', colour=15, under=dict(to='wall'))]])])
    context = {}
    _, model, diagnostics = build_plan(plan, official, context=context)
    assert not [d for d in diagnostics if d['severity'] == 'error']
    wall, _, course, tile, below = model.pieces
    assert [s['mated'] for s in context['seats']] == [6, 1, 6]
    for piece in course, below:
        assert np.allclose(piece.matrix.rows, wall.matrix.rows, atol=1e-6)
        assert np.allclose([piece.position.x, piece.position.z], [0, 0], atol=1e-6)
    assert np.allclose(tile.matrix.rows, np.eye(3), atol=1e-9)


def test_roll_on_a_top_stud_matches_yaw_for_the_cat_ear(official):
    source = load_plan(ROOT / 'examples/cat/head.plan.json')
    ear = placement(source, 'left-ear')
    seated = copy.deepcopy(source)
    entry = placement(seated, 'left-ear')
    entry.pop('at'), entry.pop('matrix')
    entry['on'] = {'to': 'face-base', 'stud': 1, 'socket': 1, 'roll': 45}
    _, model, _ = build_plan(seated, official)
    piece = next(p for p in model.pieces if p.reference.casefold() == '35480.dat' and p.position.x < 0)
    assert np.allclose([piece.position.x, piece.position.y, piece.position.z], ear['at'], atol=1e-8)
    assert np.allclose(piece.matrix.rows, ear['matrix'], atol=1e-8)


def test_technic_seats_pin_a_beam_and_hang_a_second_beam_on_the_pin(official):
    from ldraw_tools.technic_review import review_structure
    plan = dict(version=1, author='Test', sections=[dict(name='frame.ldr', description='Pinned beams', steps=[
        [dict(id='upper', ref='32523.dat', colour=71, at=[0, 0, 0])],
        [dict(id='pin', ref='2780.dat', colour=0, on=dict(to='upper', hole='hole-1', pin='grip-0'))],
        [dict(id='lower', ref='32523.dat', colour=72, on=dict(to='pin', hole='hole-1', pin='grip-1'))]])])
    context = {}
    _, model, diagnostics = build_plan(plan, official, context=context)
    assert not [d for d in diagnostics if d['severity'] == 'error']
    pin, lower = model.pieces[1], model.pieces[2]
    assert np.allclose([pin.position.x, pin.position.y, pin.position.z], [0, 10, 0])
    assert np.allclose([lower.position.x, lower.position.y, lower.position.z], [0, 20, 0])
    report = review_structure(model, official)
    assert report['joint_count'] == 2 and not [d for d in report['diagnostics'] if d['severity'] == 'error']
    assert [s['behavior'] for s in context['seats']] == ['pin', 'pin']


def test_technic_seat_keys_an_axle_and_names_a_wrong_family(official):
    plan = dict(version=1, author='Test', sections=[dict(name='axle.ldr', description='Keyed axle', steps=[
        [dict(id='brick', ref='32064a.dat', colour=71, at=[0, 0, 0])],
        [dict(id='axle', ref='3705.dat', colour=0, on=dict(to='brick', hole='hole-0', pin='shaft', slide=20))]])])
    context = {}
    _, model, diagnostics = build_plan(plan, official, context=context)
    assert not [d for d in diagnostics if d['severity'] == 'error'] and context['seats'][0]['behavior'] == 'keyed'
    axle = model.pieces[1]
    assert np.allclose([axle.position.x, axle.position.y, axle.position.z], [0, 10, 20])
    wrong = copy.deepcopy(plan)
    wrong['sections'][0]['steps'][1][0].update(ref='2780.dat', on=dict(to='brick', hole='hole-0', pin='grip-0'))
    with pytest.raises(ValueError, match='family: a pin needs a pin hole'):
        build_plan(wrong, official)
    missing = copy.deepcopy(plan)
    missing['sections'][0]['steps'][1][0]['on']['hole'] = 'hole-9'
    with pytest.raises(ValueError, match='32064a.dat ports: hole-0'):
        build_plan(missing, official)


def test_under_hangs_an_inverted_slope_by_its_studs(official):
    plan = dict(version=1, author='Test', sections=[dict(name='nose.ldr', description='Inverted slope', steps=[
        [dict(id='deck', ref='3023b.dat', colour=15, at=[0, 0, 0])],
        [dict(id='chin', ref='3665a.dat', colour=15, under=dict(to='deck'))]])])
    context = {}
    _, model, diagnostics = build_plan(plan, official, context=context)
    assert not [d for d in diagnostics if d['severity'] == 'error']
    chin = model.pieces[1]
    assert np.isclose(chin.position.y, 8)  # its top sits at the plate's underside
    assert context['seats'][0]['mode'] == 'under' and context['seats'][0]['mated'] == 2


def test_part_facts_list_reviewed_technic_ports(official):
    beam = facts(official, '32523')
    # Equally spaced holes print as one run: the IDs, kind, axis, length, first centre and step.
    assert beam['technic_ports'] == {
        'hole-0..hole-2': 'pin_hole axis +Y length 20.0, at [0.0, 0.0, -20.0] then every [0.0, 0.0, 20.0]'}
    pin = facts(official, '2780')['technic_ports']
    assert pin == {'grip-0': 'pin axis +X length 20.0, at [-10.0, 0.0, 0.0], friction',
                   'grip-1': 'pin axis +X length 20.0, at [10.0, 0.0, 0.0], friction'}


def test_connector_seats_reproduce_halcyon_flank_modules(official):
    """Modules built flat, seated by socket_at on side studs of bricks inside another module."""
    source = load_plan(ROOT / 'examples/halcyon/halcyon.plan.json')
    expected, _, _ = build_plan(source, official)
    seated = copy.deepcopy(source)
    for identity, mount, stud, side in (('flank-s', 'hull/flank-mount-0-s', 0, 10), ('flank-p', 'hull/flank-mount-0-p', 3, -10)):
        entry = placement(seated, identity)
        entry.pop('at'), entry.pop('matrix')
        entry['on'] = {'to': mount, 'face': '-Z', 'stud': stud, 'socket_at': [-110, 0, side], 'roll': -90}
    text, _, diagnostics = build_plan(seated, official)
    assert not [d for d in diagnostics if d['severity'] == 'error']
    assert text == expected
