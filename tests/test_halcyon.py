"""Keep the Halcyon's SNOT modules seated on the stud faces they were designed for."""

from ldraw_tools.builder import build_plan, load_plan
from ldraw_tools.common import ROOT
from ldraw_tools.finalize import finalize
from ldraw_tools.geometry import analyze_geometry

EXAMPLE = ROOT / 'examples/halcyon'

# (module section, mount section, mount part): seated stud/socket contacts. The intake, exhaust
# and cannon sections are placed twice, so their counts cover both placements.
SNOT_INTERFACES = {
    ('halcyon-flank-s.ldr', 'halcyon-hull.ldr', '30414.dat'): 12,
    ('halcyon-flank-p.ldr', 'halcyon-hull.ldr', '30414.dat'): 12,
    ('halcyon-pod-panel-s.ldr', 'halcyon-hull.ldr', '30414.dat'): 8,
    ('halcyon-pod-panel-p.ldr', 'halcyon-hull.ldr', '30414.dat'): 8,
    ('halcyon-intake.ldr', 'halcyon-hull.ldr', '30414.dat'): 8,
    ('halcyon-exhaust.ldr', 'halcyon-hull.ldr', '30414.dat'): 8,
    ('halcyon-aft-cap.ldr', 'halcyon-hull.ldr', '30414.dat'): 4,
    ('halcyon-cannon.ldr', 'halcyon-wing-s.ldr', '87087.dat'): 1,
    ('halcyon-cannon.ldr', 'halcyon-wing-p.ldr', '87087.dat'): 1,
    ('halcyon-cockpit.ldr', 'halcyon-hull.ldr', '3032.dat'): 4,
}


def interface_contacts(report):
    instances = {i['index']: i for i in report['instances']}
    found = {key: [] for key in SNOT_INTERFACES}
    for contact in report['contacts']:
        pair = [instances[i] for i in contact['instances']]
        for module, mount, part in SNOT_INTERFACES:
            for a, b in (pair, pair[::-1]):
                if a['section'] == module and (b['section'], b['part']) == (mount, part):
                    found[module, mount, part].append(contact)
    return found


def test_reproduces_the_reviewed_model_with_its_modules_on_their_stud_faces(official, tmp_path):
    text, model, diagnostics = build_plan(load_plan(EXAMPLE / 'halcyon.plan.json'), official)
    report = analyze_geometry(model, official, contacts='all', output_limit=5000)
    # Current complete.zip retains these historical wedge IDs as aliases.
    assert all(d['code'] == 'part.alias_or_internal' and d['severity'] == 'warning'
               and text.splitlines()[d['line_number'] - 1].split()[-1] in {'41769.dat', '41770.dat'}
               for d in diagnostics), diagnostics
    built = tmp_path / 'ai-halcyon.mpd'
    built.write_bytes(text.encode())
    steps = finalize(built, parts=official)['building_steps']
    assert built.read_bytes() == (EXAMPLE / 'halcyon.mpd').read_bytes()
    # Each wing is clamped between hull plates: the plate below comes off the hull, the one above is clamped too.
    assert steps['before']['blocked'] == 2 and (steps['blocked'], steps['locked'], steps['moved']) == (0, 0, 2)
    assert report['complete']
    assert report['occurrence_count'] == 192
    assert report['optimistic_component_count'] == 1
    assert not [d for d in report['diagnostics'] if d['severity'] == 'error']
    found = interface_contacts(report)
    for key, expected in SNOT_INTERFACES.items():
        assert len(found[key]) == expected, key
        assert all(c['residual']['distance'] < 1e-6 and c['residual']['alignment'] > 0.999999
                   for c in found[key]), key
