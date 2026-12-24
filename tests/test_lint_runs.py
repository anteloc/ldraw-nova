"""Small reproductions of the tiger's surface and the competing edits on a roof."""
from collections import Counter

import pytest
from ldraw import Model, Piece, Vector

from ldraw_tools import design_lint as design
from ldraw_tools.builder import rotation
from ldraw_tools.common import ROOT
from ldraw_tools.lint_appearance import slope_matches
from ldraw_tools.lint_runs import SLOPES, SLOPE, SUPPORTED, discover
from ldraw_tools.report import lint_summary
from test_design_lint import plan_file, row, section


def strip(n=4):
    # The long strip reproduces one cheek. The wider plate extends past the strip.
    support = row('support', '4282' if n > 4 else '3710', [0, 0, 10 if n > 4 else 0])
    x = -150 if n > 4 else -30
    return section([[support], [row(f's{i}', '54200', [x + 20*i, 0, 0]) for i in range(n)]])


def selected(report):
    numbers = report['optimization']['recommended']
    candidates = [report['candidates'][n-1] for n in numbers]
    assert all(c['number'] == n and c['selected'] for c, n in zip(candidates, numbers))
    return candidates


def test_reviewed_profiles(official, subtests):
    for name in SLOPES:
        with subtests.test(name):
            profile = SLOPES[name]
            parts = [Piece.place(code+'.dat', colour=15, position=Vector(100*i,0,0))
                     for i, code in enumerate(profile.widths)]
            scene = design.inspect_connections(Model.from_pieces(parts, name='profiles.ldr'), official)
            assert len(scene.occurrences) == len(parts)
            assert all(slope_matches(item) for item in scene.occurrences)
            # A member's origin need not be at its geometric centre.
            pair = [Piece.place(profile.widths[0]+'.dat', colour=15, position=Vector(x,0,0)) for x in (-10,10)]
            items = design.inspect_connections(Model.from_pieces(pair, name='pair.ldr'), official)
            run, = discover(dict(enumerate(items.occurrences)), design.profiles(), Counter())
            assert run.target['ref'] == profile.widths[1]+'.dat'
            assert run.target['at'] == [0,0,0]


def test_tiger_run(tmp_path_factory, official, subtests):
    for n, savings in [(4,3), (13,9)]:
        with subtests.test(f'{n} slopes'):
            tmp_path = tmp_path_factory.mktemp('case')
            path = plan_file(tmp_path/'tiger.json', strip(n))
            original = path.read_bytes()
            report = design.lint(path, official)
            assert report['validation']['checks_passed']
            assert Counter(len(c['placements']) for c in report['candidates']) == {2:n-1, 3:n-2, 4:n-3}
            assert all(c['rule'] == SLOPE for c in report['candidates'])
            if report['reasons'].get('incomplete_replacement_geometry_or_connectors'):
                # Older shadow releases expose only 1x2 replacements.
                assert all(c['status']=='unassessed' for c in report['candidates'] if len(c['placements'])>2)
                assert report['optimization']['parts_saved'] == n//2
                continue
            assert report['optimization']['parts_saved'] == savings
            assert report['optimization']['resulting_parts'] == n+1-savings
            assert report['optimization']['combined']['status'] == 'checked'
            ids = [p['id'] for c in selected(report) for p in c['placements']]
            assert len(ids) == len(set(ids)) == 4*(n//4)
            for candidate in selected(report):
                assert candidate['replacement']['ref'] == '7835.dat'
                assert candidate['visual_impact'] == 'visible_seam'
                ev, = candidate['evidence']
                assert ev['occupied_sites_before'] == ev['occupied_sites_after'] == 4
                assert ev['lost_sites'] == ev['gained_sites'] == 0
                assert len(ev['seams']) == 3
            if n == 4:
                assert all(c['selected'] or c['alternative_to'] for c in report['candidates'])
                assert report == design.lint(path, official, reference=True)
            assert path.read_bytes() == original
            assert lint_summary(report, quiet=True)['optimization']['parts_saved'] == savings


def test_roof_preserves_authored_seats(official):
    report = design.lint(ROOT/'examples/recipes/roof-slope-row.plan.json', official)
    assert len(report['candidates']) == 3
    assert report['optimization']['parts_saved'] == 2
    assert report['optimization']['combined']['occupied_sites'] == 16
    for c in selected(report):
        assert len(c['source_review']) == 2
        assert c['replacement']['ref'] == '3037.dat'
        assert c['status'] == 'conditional'


def test_mixed_widths_and_rotated_copies(tmp_path, official):
    module = strip()
    module['steps'][1][1:3] = [row('middle', '85984', [0,0,0])]
    for p in module['steps'][1]:
        p['colour'] = 16
    mounts = section([[dict(id='first', ref='deck.ldr', colour=1, at=[0,0,0]),
                       dict(id='second', ref='deck.ldr', colour=4, at=[200,0,0],
                            matrix=rotation('x', 90).rows)]], 'root.ldr')
    r = design.lint(plan_file(tmp_path/'mixed.json', mounts, module), official)
    c, = [c for c in r['candidates'] if len(c['placements'])==3]
    assert c['replacement']['ref'] == '7835.dat' and c['replacement']['at'] == [0,0,0]
    assert c['effective_colours'] == [1,4]
    if c['status'] != 'unassessed':
        assert c['selected'] and c['parts_saved'] == 4 and len(c['evidence']) == 2
        assert r['optimization']['combined']['occupied_sites'] == 8


def test_a_run_ends_at_a_shift_a_colour_or_a_step(tmp_path_factory, official, subtests):
    cases = [dict(yaw=180), dict(yaw=90), dict(at=[-10,-8,0]),
                                        dict(at=[-30,0,20]), dict(at=[-9.99,0,0])]
    for change in cases:
        with subtests.test(str(change)):
            tmp_path = tmp_path_factory.mktemp('case')
            module = strip(2)
            module['steps'][1][1].update(change)
            r = design.lint(plan_file(tmp_path/'misaligned.json', module), official)
            assert r['validation']['checks_passed'] and not r['candidates']
    tmp_path = tmp_path_factory.mktemp('ends')
    module = strip()
    module['steps'][1][-1]['colour'] = 1
    r = design.lint(plan_file(tmp_path/'colour.json', module), official)
    assert r['candidates'][-1]['reason'] == 'different_colour_bindings'
    module['steps'].append([module['steps'][1].pop()])
    r = design.lint(plan_file(tmp_path/'step.json', module), official)
    assert r['candidates'][-1]['reason'] == 'different_build_steps'
    assert '54200p01' not in SUPPORTED


def test_partial_evidence_falls_back_to_pairs(tmp_path, official, monkeypatch):
    complete = design.complete_ports
    monkeypatch.setattr(design, 'complete_ports', lambda o: complete(o) and
                        o.occurrence.part_code not in ('7825','7835'))
    r = design.lint(plan_file(tmp_path/'partial.json', strip()), official)
    assert r['counts']['unassessed'] == 3
    assert r['optimization']['parts_saved'] == 2
    assert r['coverage']['status'] == 'partial'
    assert r['assessment_coverage']['decided'] == 3
    assert r['connector_coverage']['incomplete'] == 0


def test_joint_conflict_reconsiders_alternatives(tmp_path, official, monkeypatch):
    module = strip()
    module['steps'][1].extend([row(f'b{i}', '54200', [20*i+170,0,0]) for i in range(4)])
    module['steps'][0].append(row('extra','3710',[200,0,0]))
    original = design.trial_neighbourhood

    def conflict(index, changed, trials, regular, reference):
        after, collisions, remote = original(index, changed, trials, regular, reference)
        if len(trials) == 2 and all(t.occurrence.part_code=='7835' for t in trials.values()):
            after[max(trials)].pop()
        return after, collisions, remote

    monkeypatch.setattr(design, 'trial_neighbourhood', conflict)
    r = design.lint(plan_file(tmp_path/'two.json', module), official)
    if r['counts']['unassessed']:
        pytest.skip('Requires the 1x4 slope shadow')
    assert r['optimization']['conflicts'] == 1
    assert r['optimization']['parts_saved'] == 5
    assert any(c.get('combined_conflict',{}).get('reason')=='occupied_sites_changed' for c in r['candidates'])


def test_seam_concealed_by_other_bricks(tmp_path, official):
    cover = [row('left','3005',[-10,-24,0]), row('right','3005',[10,-24,0])]
    sides = [row('front','3004',[0,-24,-20]), row('back','3004',[0,-24,20])]
    module = section([[row('base','3021',[0,0,0],yaw=90)], cover+sides, [row('top','3021',[0,-32,0],yaw=90)]])
    r = design.lint(plan_file(tmp_path/'box.json', module), official)
    c, = [c for c in r['candidates'] if [p['id'] for p in c['placements']]==['left','right']]
    assert c['visual_impact']=='low_risk'
    module['steps'].pop()
    r = design.lint(plan_file(tmp_path/'open.json', module), official)
    c, = [c for c in r['candidates'] if [p['id'] for p in c['placements']]==['left','right']]
    assert c['visual_impact']=='visible_seam'
