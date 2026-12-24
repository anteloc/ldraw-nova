import pytest
from ldraw import Model, Piece, Vector

from ldraw_tools.builder import rotation
from ldraw_tools.connectivity import inspect_connections, snap_report, apply_snap
from ldraw_tools.connection_adapter import connection_contacts
from ldraw_tools.technic import registry, definition, managed
from ldraw_tools.technic_review import review_structure


def model(*placements):
    return Model.from_pieces([Piece.place(code, colour=4, position=Vector(*at), matrix=matrix)
                             for code, at, matrix in placements], name='structure.ldr')


I = rotation()
PIN_Y = rotation('z', 90)
AXLE_Z = rotation('y', -90)


def errors(report):
    return {d['code'] for d in report['diagnostics'] if d['severity'] == 'error'}


def warnings(report):
    return {d['code'] for d in report['diagnostics'] if d['severity'] == 'warning'}


@pytest.mark.exhaustive
def test_registry_matches_geometry(official):
    assert not [c for c in registry()['parts'] if not definition(official.geometry(c))]


def test_registry_removes_phantom_holes(official):
    connections = inspect_connections(model(('32523', (0, 0, 0), I)), official).occurrences[0].connections
    assert len(connections) == 3 and all(managed(f) for f in connections)
    assert definition(official.geometry('32064')) and definition(official.geometry('4265c'))


def test_collar_in_bore_and_tip_touch_are_not_connections(official, subtests):
    for y in [0, 30]:
        with subtests.test(f'pin at {y}'):
            m = model(('32523', (0, 0, 0), I), ('2780', (0, y, 0), PIN_Y))
            assert not connection_contacts(inspect_connections(m, official))
            assert 'technic.invalid_seating' in errors(review_structure(m, official))


def test_pin_snap_seats_a_grip_and_reports_friction(official):
    m = model(('32523', (0, 0, 0), I), ('2780', (100, 0, 0), I))
    snap = snap_report(m, official, 1, 0, limit=1)
    candidate = snap['candidates'][0]
    assert abs(candidate['local_placement']['at'][1]) == 10
    fitted = apply_snap(m, snap)
    report = review_structure(fitted, official)
    assert report['joint_count'] == 1 and report['joints'][0]['friction'] is True
    assert not errors(report)


def test_cross_axle_bearing_keyed_roll_and_wrong_family(official):
    bearing = model(('3700', (0, 0, 0), I), ('3705', (0, 10, 0), AXLE_Z))
    report = review_structure(bearing, official)
    assert report['joints'][0]['behavior'] == 'bearing'
    assert 'technic.bearing_rotation' in {d['code'] for d in report['diagnostics']}
    keyed = model(('32064a', (0, 0, 0), I), ('3705', (0, 10, 0), AXLE_Z))
    assert review_structure(keyed, official)['joints'][0]['behavior'] == 'keyed'
    rolled = model(('32064a', (0, 0, 0), I), ('3705', (0, 10, 0), AXLE_Z*rotation('x', 45)))
    assert 'technic.invalid_seating' in errors(review_structure(rolled, official))
    wrong = model(('32064a', (0, 0, 0), I), ('2780', (0, 10, 10), AXLE_Z))
    assert not review_structure(wrong, official)['joints']


def test_mixed_connector_ports(official):
    m = model(('3700', (0, 0, 0), I), ('43093', (0, 10, 10), AXLE_Z),
              ('32064a', (0, 0, 20), I))
    report = review_structure(m, official)
    assert {j['behavior'] for j in report['joints']} == {'pin', 'keyed'}
    assert not errors(report)


def test_a_partly_filled_grip_or_an_off_centre_layer_is_a_warning(official):
    # Thin beam holes have odd half-module Z offsets.
    thin = ('32063', (0, 5, 10), I)
    m = model(thin, ('2780', (0, 10, 0), PIN_Y))
    # Half a grip holds weakly but can be built (official studded sets do it): a warning, not an error.
    report = review_structure(m, official)
    assert 'technic.incomplete_grip' in warnings(report) and 'technic.incomplete_grip' not in errors(report)
    filled = model(thin, ('32063', (0, -5, 10), I), ('2780', (0, 10, 0), PIN_Y))
    report = review_structure(filled, official)
    assert not errors(report) and 'technic.incomplete_grip' not in warnings(report)
    # A thin liftarm in the middle of a grip: buildable, as official studded sets show, so not an error.
    off = model(('32063', (0, 0, 10), I), ('2780', (0, 10, 0), PIN_Y))
    report = review_structure(off, official)
    assert 'technic.invalid_seating' in warnings(report) and 'technic.invalid_seating' not in errors(report)


def test_bent_arm_end_hole_keys_an_axle_turned_by_the_bend(official):
    # Hole 6 of the 53.13-degree bent liftarm 32348 is on the bent segment: its cross is turned with it.
    from ldraw import Matrix
    turned = Matrix([[0, -0.6, 0.8], [1, 0, 0], [0, 0.8, 0.6]])  # axle along Y, cross turned 53.13 degrees
    seated = model(('32348', (0, 0, 0), I), ('3705', (48, 0, 96), turned))
    report = review_structure(seated, official)
    assert 'technic.invalid_seating' not in errors(report) | warnings(report)
    square = model(('32348', (0, 0, 0), I), ('3705', (48, 0, 96), PIN_Y))
    # Reported; a warning because 32348's ports are derived, not hand-reviewed.
    assert 'technic.invalid_seating' in warnings(review_structure(square, official))


def test_seating_errors_need_reviewed_ports_on_every_part(official):
    # Two reviewed beams on one pin span: an error. Two derived bent liftarms on one axle span: the
    # same conflict, reported as a warning (derived ports fire too often on official sets for errors).
    reviewed = model(('32523', (0, 0, 0), I), ('32523', (0, 0, 0), I), ('2780', (0, 10, 0), PIN_Y))
    assert 'technic.occupied_span' in errors(review_structure(reviewed, official))
    derived = model(('32348', (0, 0, 0), I), ('32348', (0, 0, 0), I), ('3705', (0, 0, 0), PIN_Y))
    report = review_structure(derived, official)
    assert 'technic.occupied_span' in warnings(report) and 'technic.occupied_span' not in errors(report)
    doubled = model(('32523', (0, 0, 0), I), ('2780', (0, 10, 0), PIN_Y), ('2780', (0, 10, 0), PIN_Y))
    assert 'technic.occupied_hole' in errors(review_structure(doubled, official))


def test_axle_accepts_disjoint_bushes_and_requires_retention(official):
    m = model(('32064a', (0, 0, 0), I), ('3705', (0, 10, 0), AXLE_Z),
              ('3713', (0, 10, -20), I), ('3713', (0, 10, 20), I))
    report = review_structure(m, official)
    assert report['joint_count'] == 3
    assert 'technic.axial_retention' not in {d['code'] for d in report['diagnostics']}
    assert not errors(report)
    pending = model(('32064a', (0, 0, 0), I), ('3705', (0, 10, 0), AXLE_Z),
                    ('3713', (0, 10, -20), I), ('3713', (100, 10, 20), I))
    snap = snap_report(pending, official, 3, 1, limit=20)
    assert any(c['collision']['status'] != 'blocked' and c['local_placement']['at'][2] >= 20
               for c in snap['candidates'])


def test_connected_pivot_is_not_a_restrained_frame(official):
    placements = [('32523', (0, 0, 0), I), ('32523', (0, 20, 0), I), ('3673', (0, 10, 0), PIN_Y)]
    report = review_structure(model(*placements), official, contract={'version': 1, 'require_rigid': True})
    assert 'technic.structural_restraint' in errors(report)
    restrained = review_structure(model(*placements, ('2780', (0, 10, 20), PIN_Y)), official,
                                   contract={'version': 1, 'require_rigid': True})
    assert not errors(restrained) and len(restrained['restrained_groups']) == 1


def test_required_second_mount_and_contract_indices(official):
    m = model(('32523', (0, 0, 0), I), ('32523', (0, 20, 0), I), ('2780', (0, 10, 0), PIN_Y),
              ('2780', (0, 10, 40), PIN_Y))
    c = {'version': 1, 'required_joints': [{'between': [3, 1]}]}
    assert 'technic.missing_required_joint' in errors(review_structure(m, official, contract=c))
    with pytest.raises(ValueError, match='absent'):
        review_structure(m, official, contract={'version': 1, 'required_joints': [{'between': [0, 100]}]})
    with pytest.raises(ValueError, match='revision'):
        review_structure(m, official, contract={'version': 1, 'model_sha256': '0'*64})


def test_assembly_order_and_geometry_revision_are_explicit(official):
    from dataclasses import replace
    from ldraw_tools.builder import build_plan
    plan = dict(version=1, author='Tests', sections=[dict(name='main.ldr', description='Pin insertion order', steps=[
        [dict(id='beam', ref='32523.dat', colour=4, at=[0, 0, 0])],
        [dict(id='pin', ref='2780.dat', colour=0, at=[0, 10, 0], matrix=PIN_Y.rows)],
        [dict(id='second', ref='32523.dat', colour=4, at=[0, 20, 0])],
    ])])
    _, m, ds = build_plan(plan, official)
    contract = {'version': 1, 'assembly': [{'connector': 1, 'before': [2]}]}
    assert not errors(review_structure(m, official, contract=contract))
    contract['assembly'][0]['before'] = [0]
    assert 'technic.insertion_order' in errors(review_structure(m, official, contract=contract))
    g = official.geometry('32523')
    assert definition(replace(g, points=(*g.points, Vector(100, 0, 0)))) is None


def test_structural_recipes_meet_declared_mounts_and_geometry(official, subtests):
    cases = [('reinforced-frame', 2), ('box-chassis', 2),
                                          ('frame-tower', 1), ('frame-tower', 3), ('service-platform', 2)]
    for name, levels in cases:
        with subtests.test(f'{name}, {levels} levels'):
            from ldraw_tools.technic_recipes import structure_plan
            from ldraw_tools.builder import build_plan
            from ldraw_tools.geometry import analyze_geometry
            plan, contract = structure_plan(name, levels=levels)
            _, m, diagnostics = build_plan(plan, official)
            assert not [d for d in diagnostics if d['severity']=='error']
            report = review_structure(m, official, contract=contract)
            assert report['checks_passed'] and len(report['restrained_groups']) == 1
            assert not [d for d in analyze_geometry(m, official)['diagnostics'] if d['severity']=='error']


def test_structural_discovery_uses_selected_content_not_parent_theme():
    from ldraw_tools.discovery import structural_candidate
    row = dict(kind='submodels', description='A static chassis frame', theme='Technic',
               parent_description='Working gearbox and engine mechanism')
    assert structural_candidate(row, {'bom': [{'description': 'Technic Beam 5'}]})
    assert not structural_candidate(row, {'bom': [{'description': 'Technic Gear 16 Tooth'}]})
    assert not structural_candidate(dict(row, description='Motor and gearbox'))
    assert structural_candidate({'kind': 'parts', 'part': '2780.dat'})
    assert not structural_candidate({'kind': 'parts', 'part': '3648.dat'})


def test_filtered_contacts_match_exhaustive_search_with_transformed_and_misaligned_parts(official, subtests):
    for angle in [0, 17.4, 90]:
        with subtests.test(f'{angle} degrees'):
            from ldraw.connection_types import connection_residual
            from ldraw.inspection import ConnectionContact
            from ldraw_tools.technic import contacts, fit, MALE, Kind, Status, TOL
            from ldraw_tools.technic_recipes import structure_plan
            from ldraw_tools.builder import build_plan
            plan, _ = structure_plan('frame-tower', levels=2)
            _, original, _ = build_plan(plan, official)
            r = rotation('x', angle) * rotation('z', angle)
            pieces = [Piece.place(p.reference, colour=p.colour, position=r*p.position+Vector(-500, 60, -140), matrix=r*p.matrix)
                      for p in original.pieces]
            # Include wrong seating and long, partially engaged axles near tolerances.
            pieces += [Piece.place(code, colour=4, position=Vector(*at), matrix=matrix) for code, at, matrix in [
                ('32523.dat', (0, 0, 0), I), ('2780.dat', (0, 30.1, 0), PIN_Y),
                ('3705.dat', (0, 0, 40), AXLE_Z), ('3713.dat', (0, 0, 75.19), I)]]
            inspection = inspect_connections(Model.from_pieces(pieces, name='all.ldr'), official)
            expected = []
            for i, first in enumerate(inspection.occurrences):
                for second in inspection.occurrences[i+1:]:
                    for a in first.connections:
                        for b in second.connections:
                            details = fit(a, b)
                            if details is None:
                                continue
                            male = a if a.kind in MALE else b
                            expected.append(ConnectionContact(first, second, a, b, connection_residual(a, b),
                                Status.POTENTIAL if male.kind is Kind.PIN and details['engagement'] < male.length-TOL
                                else Status.CONFIRMED))
            assert list(contacts(inspection)) == expected
