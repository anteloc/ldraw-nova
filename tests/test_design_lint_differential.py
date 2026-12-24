"""Compare complete reports and the trial graph against the full-scene oracle."""
from dataclasses import replace
from unittest.mock import patch

from ldraw import Model, Piece, Vector
import pytest

from ldraw_tools import design_lint as design
from ldraw_tools.collision import collision_pairs
from ldraw_tools.common import ROOT
from ldraw_tools.connection_adapter import connection_contacts, query_frames
from ldraw_tools.connectivity import inspect_connections
from ldraw_tools.geometry import InspectedConnectivity, components, profiles
from ldraw_tools.lint_scene import LintSceneIndex


@pytest.mark.exhaustive
def test_repository_reports_match_the_full_scene(official, subtests):
    cases = [
        ('building-fittings/porch/scene.plan.json', 100),
        ('building-fittings/battlement/scene.plan.json', 100),
        ('building-atlas/details/market-stall/scene.plan.json', 100),
        ('7893-boarding-stairs/7893-boarding-stairs.mpd', 100),
    ]
    for source, budget in cases:
        with subtests.test(source):
            path = ROOT / 'examples' / source
            original = path.read_bytes()
            reference = design.lint(path, official, max_candidates=budget, reference=True)
            assert reference['validation']['checks_passed']
            # Includes exact diagnostics, paths, ordered witnesses, sites, grades and budgets.
            assert design.lint(path, official, max_candidates=budget) == reference
            assert path.read_bytes() == original


def scene_at(parts, placements):
    pieces = [Piece.place(code + '.dat', colour=4, position=Vector(*position))
              for code, position in placements]
    return inspect_connections(Model.from_pieces(pieces, name='test.ldr'), parts)


def partition(items, contacts):
    return components([o.index for o in items],
                      [(c.first_occurrence.index, c.second_occurrence.index) for c in contacts])


def compare_edit(official, scene, changed, replacements):
    frames = query_frames(scene)
    original = connection_contacts(scene, frames=frames)
    baseline = InspectedConnectivity(scene, official, original, partition(scene.occurrences, original), frames)
    index = LintSceneIndex(baseline)
    assert index.supports_trial(changed, replacements)
    trial = replace(scene, occurrences=tuple(replacements.get(o.index, o) for o in scene.occurrences
                                            if o.index not in changed or o.index in replacements))
    full = connection_contacts(trial)
    def incident(contact, owners):
        return contact.first_occurrence.index in owners or contact.second_occurrence.index in owners

    local = index.incident_contacts(changed, replacements)
    assert local == [c for c in full if incident(c, replacements)]
    retained = [c for c in original if not incident(c, changed)]
    after = partition(trial.occurrences, retained + local)
    assert after == partition(trial.occurrences, full)
    regular = profiles()
    expected = [hit for hit in collision_pairs(trial, regular) if replacements.keys() & set(hit['instances'])]
    actual = [hit for hit in index.collisions(changed, replacements, regular)
              if replacements.keys() & set(hit['instances'])]
    assert actual == expected
    return baseline.components, after, local, actual


def test_an_edit_gives_the_contacts_of_the_full_scene(official):
    # Removing a bridge splits its component and joins a new peer.
    scene = scene_at(official, [('3004', (0, 0, -10)), ('3004', (0, 0, 10)),
                                ('3022', (0, -8, 0)), ('3003', (200, 0, 0))])
    moved, = scene_at(official, [('3022', (200, -8, 0))]).occurrences
    moved = replace(moved, attribution=replace(moved.attribution, index=2))
    before, after, _, _ = compare_edit(official, scene, {2}, {2: moved})
    assert before == [[0, 1, 2], [3]]
    assert after == [[0], [1], [2, 3]]
    # Merging two independent caps would join their supports.
    scene = scene_at(official, [('3004', (0, 0, -10)), ('3004', (0, 0, 10)),
                                ('3023b', (0, -8, -10)), ('3023b', (0, -8, 10))])
    cap, = scene_at(official, [('3022', (0, -8, 0))]).occurrences
    cap = replace(cap, attribution=replace(cap.attribution, index=2))
    before, after, found, _ = compare_edit(official, scene, {2, 3}, {2: cap})
    assert before == [[0, 2], [1, 3]] and after == [[0, 1, 2]]
    assert len(found) == 4
    # The new upper plate can seat on both a formerly distant peer and the other
    # replacement. Each stud has a tie between two coincident female features.
    scene = scene_at(official, [('3022', (200, -8, 0)), ('3003', (0, 0, 0)), ('3003', (400, 0, 0))])
    plate, brick = scene_at(official, [('3022', (0, -8, 0)), ('3003', (0, 0, 0))]).occurrences
    socket = next(f for f in plate.connections if f.kind.value == 'stud_receptacle')
    plate = replace(plate, connections=(*plate.connections, replace(socket, feature_id='000-competing-seat')))
    brick = replace(brick, attribution=replace(brick.attribution, index=2))
    before, after, found, collisions = compare_edit(official, scene, {0, 2}, {0: plate, 2: brick})
    assert before == [[0], [1], [2]] and after == [[0, 1, 2]]
    assert [c.second_occurrence.index for c in found if c.first.feature_id == '000-competing-seat'] == [1, 2]
    assert any(hit['status'] == 'rectangular_body_overlap' for hit in collisions)


@pytest.mark.exhaustive
def test_unknown_matcher_uses_full_trial_and_keeps_validated_baseline(official, monkeypatch):
    path = ROOT / 'examples/building-fittings/porch/scene.plan.json'
    reference = design.lint(path, official, reference=True)
    monkeypatch.setattr('ldraw_tools.lint_scene.version', lambda name: 'future')
    with patch.object(design, 'connection_contacts', wraps=connection_contacts) as full:
        assert design.lint(path, official) == reference
    # One scene per assessed proposal plus the simultaneous selection.
    assert full.call_count == reference['assessment_coverage']['evaluated'] + 1
    assert all(any(o.occurrence.source_model.name == 'lint-preview.ldr' for o in call.args[0].occurrences)
               for call in full.call_args_list)


def test_full_fallback_detects_displaced_stationary_contact(tmp_path, official, monkeypatch):
    from test_design_lint import cap, deck, plan_file, row
    model = deck()
    model['steps'][0].extend([row('remote-base', '3003', [200,0,0]),
                              row('remote-cap', '3022', [200,-8,0])])
    path = plan_file(tmp_path/'deck.json', model)
    original = design.connection_contacts

    def contacts(scene):
        found = original(scene)
        if not any(o.occurrence.source_model.name == 'lint-preview.ldr' for o in scene.occurrences):
            return found
        return [c for c in found if {c.first_occurrence.index, c.second_occurrence.index} != {1,2}]

    monkeypatch.setattr(design, 'connection_contacts', contacts)
    monkeypatch.setattr(LintSceneIndex, 'supports_trial', lambda *_: False)
    candidate = cap(design.lint(path, official))
    assert candidate['status'] == 'rejected' and candidate['reason'] == 'stationary_sites_changed'
    lost = candidate['evidence'][0]['stationary_sites_changed']['lost']
    assert len(lost) == 4 and lost[0]['first_path'] == (1,)


def test_large_stud_field_pruning_matches_native_contacts_at_tolerance(official, subtests):
    for angle in [0, 90, 37]:
        with subtests.test(f'{angle} degrees'):
            from ldraw_tools.builder import rotation
            from ldraw_tools.contact_index import FrameIndex, StudEntryFilter
            rot = rotation('z', angle)
            pieces = [Piece.place('3811.dat', colour=4, position=Vector(0,0,0), matrix=rot)]
            for x, gap in [(-80, 0), (0, 0.25), (80, 0.25000001)]:
                pieces.append(Piece.place('3022.dat', colour=4, position=rot * Vector(x,-8-gap,0), matrix=rot))
            scene = inspect_connections(Model.from_pieces(pieces, name='entry.ldr'), official)
            frames = query_frames(scene)
            native = frames.connection_contacts()
            assert native and tuple(FrameIndex(frames).contacts()) == native
            base, tile = (StudEntryFilter(item) for item in frames.occurrences[:2])
            if angle == 37:
                assert base.facing(tile) is base.item
            else:
                assert len(base.facing(tile).connections) < len(base.item.connections)
