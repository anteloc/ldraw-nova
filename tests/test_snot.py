"""Real SNOT seating, preserved reference inventory, and bounded socket adaptation."""
from collections import Counter
from dataclasses import replace
import hashlib
import json

import numpy as np
import pytest
from ldraw import Model, Piece, Vector
from ldraw.connection_types import ConnectionKind, CylindricalCaps, SectionShape

from ldraw_tools.builder import build_plan, load_plan, rotation
from ldraw_tools.common import ROOT, jsonable
from ldraw_tools.connection_adapter import query_frames
from ldraw_tools.connectivity import inspect_connections, snap_report, apply_snap
from ldraw_tools.document import parse_source
from ldraw_tools.geometry import analyze_geometry, components

REFERENCE = ROOT / 'examples/parrot'


@pytest.mark.parametrize('code,height', [('22885',40), ('67329',40), ('47457',16)])
@pytest.mark.parametrize('axis,degrees', [('y',0), ('z',90), ('x',90), ('z',37)])
def test_deep_socket_snap_in_rigid_orientations(official, code, height, axis, degrees):
    orient = rotation(axis, degrees)
    origin = Vector(130,50,80)
    original = official.connections(code)
    hole = next(f for f in original if f.kind is ConnectionKind.PIN_HOLE
                and f.position.x == -10 and f.position.z == 0)
    stud = next(f for f in official.connections('3023b') if f.kind is ConnectionKind.STUD
                and f.position.x == -10 and f.position.z == 0)
    model = Model.from_pieces([
        Piece.place('3023b', colour=4, position=origin, matrix=orient),
        Piece.place(code, colour=15, position=origin+orient*Vector(0,-height-20,0), matrix=orient),
    ], name='socket.ldr')
    report = snap_report(model, official, 1, 0,
                         moving_feature=hole.feature_id, fixed_feature=stud.feature_id)
    candidate = report['candidates'][0]
    assert candidate['position'] == pytest.approx(jsonable(origin+orient*Vector(0,-height,0)))
    assert np.allclose(candidate['matrix'], orient.rows)
    assert candidate['contact_status'] == 'potential'
    assert candidate['collision']['status'] != 'blocked'
    assert analyze_geometry(apply_snap(model,report),official)['optimistic_component_count'] == 1
    assert official.connections(code) == original  # Native metadata is not rewritten.


def one_socket(official, **change):
    """67329's authored round socket, alone in an inspection, with one property changed."""
    inspection = inspect_connections(Model.from_pieces([Piece.place('67329',colour=15)], name='socket.ldr'),official)
    item = inspection.occurrences[0]
    feature = next(f for f in item.connections if f.kind is ConnectionKind.PIN_HOLE)
    section = replace(feature.profile.sections[0],**{k:v for k,v in change.items() if k in {'radius','length','flexible','shape'}})
    profile = replace(feature.profile,sections=(section,),**{k:v for k,v in change.items() if k in {'caps','centered'}})
    feature = replace(feature,profile=profile)
    return feature, replace(inspection,occurrences=(replace(item,connections=(feature,)),))


@pytest.mark.parametrize('change', [{}, dict(length=4.0), dict(length=5.0), dict(length=20.0),
                                    dict(caps=CylindricalCaps.NONE)])
def test_a_stud_sized_opening_is_a_socket_at_any_depth(official, change):
    feature, inspection = one_socket(official,**change)
    found = query_frames(inspection).occurrences[0].connections
    assert found[0] == feature  # The authored hole stays, so pins still mate it.
    socket, = found[1:]
    assert socket.kind is ConnectionKind.STUD_RECEPTACLE
    assert abs(socket.position-feature.position) < 1e-9
    assert socket.axis.dot(feature.axis) < -.999999  # Outward, as the stud contact test expects.
    assert socket.feature_id == feature.feature_id  # Plans select connectors by this ID.


@pytest.mark.parametrize('change', [dict(radius=4.0), dict(radius=8.0), dict(length=3.0), dict(flexible=True),
                                    dict(shape=SectionShape.AXLE), dict(centered=True)])
def test_other_openings_are_not_sockets(official, change):
    feature, inspection = one_socket(official,**change)
    assert query_frames(inspection).occurrences[0].connections == (feature,)


def test_parrot_head_is_connected_and_removed_eye_is_detected(official):
    _, head, diagnostics = build_plan(load_plan(REFERENCE/'head.plan.json'),official)
    assert not diagnostics
    report = analyze_geometry(head,official,contacts='all')
    assert report['occurrence_count'] == 14
    assert report['optimistic_component_count'] == 1
    assert not [d for d in report['diagnostics'] if d['severity']=='error']
    eye = next(p for p in head.pieces if p.reference=='14769p0k.dat')
    moved = replace(eye,position=eye.position+Vector(0,0,20))
    broken = replace(head,objects=[moved if obj is eye else obj for obj in head.objects])
    assert analyze_geometry(broken,official)['optimistic_component_count'] > 1


def test_parrot_preparation_preserves_inventory_and_removes_rounding(official):
    manifest = json.loads((REFERENCE/'preparation.json').read_text())
    assert hashlib.sha256((REFERENCE/'source.ldr').read_bytes()).hexdigest() == manifest['original_sha256']
    source = parse_source(REFERENCE/'source.ldr')
    text, prepared, diagnostics = build_plan(load_plan(REFERENCE/'parrot.plan.json'),official)
    # Current complete.zip retains these historical wedge IDs as aliases.
    assert all(d['code'] == 'part.alias_or_internal' and d['severity'] == 'warning'
               and text.splitlines()[d['line_number'] - 1].split()[-1] in {'43722.dat', '43723.dat'}
               for d in diagnostics), diagnostics
    def inventory(model):
        return Counter((('3023b.dat' if o.reference=='3023.dat' else o.reference),o.colour.code)
                       for o in model.iter_occurrences())
    assert inventory(prepared) == inventory(source)
    report = analyze_geometry(prepared,official,contacts='all',output_limit=1000)
    assert report['occurrence_count'] == 66
    assert report['complete']
    assert not [d for d in report['diagnostics'] if d['severity']=='error']
    # The source's own overlaps are CAD rounding, which is no error.
    original = analyze_geometry(source,official,contacts='none')
    assert not any(d['code']=='assembly.body_overlap' for d in original['diagnostics'])
    assert 0 < max(p['correction_distance_ldu'] for p in manifest['parts']) < 0.012

    # These authored sockets are recessed relative to the part's overall box.
    # Check their actual entry frames without overriding the generic checker.
    evidence = json.loads((REFERENCE/'interface-evidence.json').read_text())
    inspection = query_frames(inspect_connections(prepared,official))
    edges = [contact['instances'] for contact in report['contacts']]
    for interface in evidence['interfaces']:
        a,b = interface['prepared_occurrences']
        owners = [inspection.occurrences[i] for i in (a,b)]
        assert [o.occurrence.reference for o in owners] == interface['parts']
        # The current library adds an identity alias hop for these two wedges.
        # Keep the recorded connector suffix and all geometric checks unchanged.
        alias_prefixes = {'43722.dat': '43722a@R0/', '43723.dat': '43723a@R0/'}
        features = [{f.feature_id.removeprefix(alias_prefixes.get(o.occurrence.reference, '')): f
                     for f in o.connections} for o in owners]
        for match in interface['matches']:
            stud,socket = features[0][match['stud']],features[1][match['socket']]
            assert stud.kind is ConnectionKind.STUD
            assert socket.kind is ConnectionKind.STUD_RECEPTACLE
            assert abs(stud.position-socket.position) < 1e-7
            assert stud.axis.dot(socket.axis) < -0.999999
        edges.append((a,b))
    assert len(components(list(range(66)),edges)) == 1
