"""Keep the cat's diagonal details and repeated joints seated when examples change."""

from ldraw_tools.builder import build_plan, load_plan
from ldraw_tools.common import ROOT
from ldraw_tools.geometry import analyze_geometry

REFERENCE = ROOT / 'examples/cat'


# The tail's axles (32062, 2736) sit in the axle holes of a System elbow (25214). Technic ports used to
# pair only with other ports, which left the tail as two loose groups; they now mate with it. The face
# hangs on a bracket (99781) whose sockets are recessed behind its own edge.
def test_cat_examples_reproduce_reviewed_models(official, subtests):
    for name, count, groups in [('head',16,1), ('leg',3,1), ('cat',55,1)]:
        with subtests.test(name):
            text, model, diagnostics = build_plan(load_plan(REFERENCE/f'{name}.plan.json'),official)
            assert not diagnostics
            assert text.encode() == (REFERENCE/f'{name}.mpd').read_bytes()
            report = analyze_geometry(model,official,contacts='all')
            assert report['complete']
            assert report['occurrence_count'] == count
            assert report['optimistic_component_count'] == groups
            assert not [d for d in report['diagnostics'] if d['severity']=='error']
