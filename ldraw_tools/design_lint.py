"""Read-only design suggestions. Evaluate runs against every installed copy."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import replace
from importlib.metadata import version
from itertools import product
from pathlib import Path

import numpy as np
from ldraw import Matrix, Model, Piece, Vector
from ldraw.lines import Comment, MetaCommand

from .builder import load_plan
from .collision import TOLERANCE, collision_pairs
from .common import jsonable, normalized
from .connection_adapter import connection_contacts, query_frames
from .connectivity import inspect_connections, placement_path
from .document import physical_context, section_table
from .geometry import InspectedConnectivity, components, geometry_complete, profiles
from .lint_plan import PlanDependencies
from .contact_index import FrameIndex
from .lint_scene import LintSceneIndex, by_owner
from .lint_appearance import Visibility, slope_matches
from .lint_runs import EPS, FAMILY, RECTANGLE, SLOPE, SUPPORTED, adjacent_pairs as adjacent_pairs, discover
from .lint_selection import Choice, recommend
from .validation import validate_file, validate_text
from .workflow import build_checked, check_model

RULE = RECTANGLE  # Original pair rule ID, retained for consumers of the policy study.
CAVEATS = {
    'plan_dependencies': 'Preserve the authored bindings listed in source_review. The replacement pose is a geometric '
                         'target. Remap dependent sites and verify placement positions and orientations after rebuilding.',
    'existing_overlap_requires_review': 'A previously overlapping neighbour still overlaps the replacement bounds. '
                                        'The available overlap measurements have not increased. Inspect material clearance.',
    'weaker_contact_evidence': 'The occupied interface is geometrically equivalent, but the matcher reports lower '
                               'confidence or a lower contact grade. Review the before and after sites.',
    'potential_contact': 'At least one occupied site relies on a potential connector match. Check the mating surfaces.',
    'competing_connector_claims': 'Another original part also claims an occupied peer feature. Check exclusive occupancy.',
}


def complete_ports(item):
    meta = item.local.connection_metadata
    return meta is not None and str(meta.coverage) == 'complete'


def endpoint(feature):
    return dict(feature=feature.feature_id, kind=str(feature.kind), role=str(feature.role),
                position=jsonable(feature.position), axis=jsonable(feature.axis),
                confidence=feature.confidence, source=str(feature.source))


def seats(items, contacts):
    """Match by the stationary occurrence and feature. Member IDs can differ between moulds."""
    occupied = {}
    claimed = set()
    for item in items:
        for own, peer, other, status in contacts[item.index]:
            if not complete_ports(peer):
                return occupied, 'incomplete_peer_connectors'
            if ({str(own.kind), str(other.kind)} != {'stud', 'stud_receptacle'} or
                    not own.feature_id or not other.feature_id):
                return occupied, 'unverified_mating_site'
            key = peer.index, other.feature_id
            member_site = item.index, own.feature_id
            if key in occupied or member_site in claimed:
                return occupied, 'ambiguous_occupation'
            claimed.add(member_site)
            occupied[key] = dict(grade=status, member=endpoint(own), peer=endpoint(other))
    return occupied, None


def compare_sites(old, new, paths, row):
    row.update(occupied_sites_before=len(old), occupied_sites_after=len(new),
               lost_sites=len(old.keys() - new.keys()), gained_sites=len(new.keys() - old.keys()),
               potential_before=sum(v['grade'] == 'potential' for v in old.values()),
               potential_after=sum(v['grade'] == 'potential' for v in new.values()), sites=[])
    changed_pose = False
    weaker = False
    for key in sorted(old.keys() | new.keys()):
        previous, current = old.get(key), new.get(key)
        row['sites'].append(dict(peer_path=paths[key[0]], feature=key[1],
                                 world_ldu=(previous or current)['peer']['position'],
                                 before=previous['grade'] if previous else None,
                                 after=current['grade'] if current else None,
                                 before_endpoints=previous and {k: previous[k] for k in ('member', 'peer')},
                                 after_endpoints=current and {k: current[k] for k in ('member', 'peer')}))
        if previous is None or current is None:
            continue
        weaker |= previous['grade'] == 'confirmed' and current['grade'] != 'confirmed'
        for side in ('member', 'peer'):
            a, b = previous[side], current[side]
            # Roll about an ordinary circular stud axis is immaterial.
            changed_pose |= (a['kind'] != b['kind'] or a['role'] != b['role'] or
                             not np.allclose(a['position'], b['position'], atol=EPS, rtol=0) or
                             not np.allclose(a['axis'], b['axis'], atol=EPS, rtol=0))
            weaker |= b['confidence'] < a['confidence']
    if old.keys() != new.keys():
        return 'occupied_sites_changed'
    if changed_pose:
        return 'occupied_pose_changed'
    if weaker:
        row['caveats'].append('weaker_contact_evidence')
    if row['potential_after']:
        row['caveats'].append('potential_contact')
    return None


def colour_token(colour):
    if colour.code is not None:
        return colour.code
    return '0x2' + colour.rgb.removeprefix('#')


def source_location(item, path, source_map, step):
    occ = item.occurrence
    location = dict(file=str(path), section=occ.source_model.name, step=step,
                    ref=occ.reference, colour=colour_token(occ.piece.colour))
    if source_map is None:
        return dict(location, line=occ.source_line)
    row = source_map[item.index]
    if row['authored'] and row['sources']:
        origin = row['sources'][-1]
        return dict(location, file=origin['file'], pointer=origin['pointer'], id=origin['placement'])
    return dict(location, generated_line=occ.source_line, authored=False)


def replacement_inspection(parts, first, target):
    """Expand a real catalogue part, then retain the first member's peer identity in the trial."""
    parent = np.eye(4)
    for hop in first.occurrence.path[:-1]:
        frame = np.eye(4)
        frame[:3, :3] = hop.piece.matrix.rows
        frame[:3, 3] = jsonable(hop.piece.position)
        parent = parent @ frame
    piece = Piece.place(target['ref'], colour=first.occurrence.colour.code,
                        position=Vector(*(parent[:3, :3] @ target['at'] + parent[:3, 3])),
                        matrix=Matrix((parent[:3, :3] @ target['matrix']).tolist()))
    trial = inspect_connections(Model.from_pieces([piece], name='lint-preview.ldr'), parts)
    if not geometry_complete(trial):
        return None
    item = trial.occurrences[0]
    return replace(item, attribution=replace(item.attribution, index=first.index))


def overlap_box(a, b):
    return (np.maximum(jsonable(a.bounds.min), jsonable(b.bounds.min)),
            np.minimum(jsonable(a.bounds.max), jsonable(b.bounds.max)))


def envelope_covered(box, originals):
    """Check that the measured AABB footprint stays within the old pairwise overlaps."""
    low, high = box
    intervals = []
    for axis in range(3):
        cuts = sorted({low[axis], high[axis]} | {p[axis] for bounds in originals for p in bounds
                                                 if low[axis] < p[axis] < high[axis]})
        intervals.append([(a + b) / 2 for a, b in zip(cuts, cuts[1:]) if b - a > TOLERANCE])
    return all(any(np.all(a - TOLERANCE <= point) and np.all(point <= b + TOLERANCE) for a, b in originals)
               for point in product(*intervals))


def classify_overlap(index, hit, members, trials, regular):
    """Compare the same installed neighbours, including pairs of edited copies."""
    a, b = hit['instances']
    originals = []
    boxes = []
    field = 'body_penetration' if hit['status'] == 'rectangular_body_overlap' else 'oriented_penetration'
    for i in members.get(a, (a,)):
        for j in members.get(b, (b,)):
            old = index.original_hit(i, j, regular)
            if old is None or old['status'] == 'oriented_bounds_separated':
                continue
            originals.append(old)
            if old['status'] == hit['status'] and (hit[field] is None or
                                                  old[field] is not None and old[field] + TOLERANCE >= hit[field]):
                boxes.append(overlap_box(index.original[i], index.original[j]))
    box = overlap_box(trials.get(a, index.original[a]), trials.get(b, index.original[b]))
    if boxes and envelope_covered(box, boxes):
        return 'existing_overlap_requires_review', originals
    if hit['status'] == 'rectangular_body_overlap':
        if any(old['status'] == hit['status'] for old in originals):
            # A larger minimum separating translation or stud-inclusive AABB
            # alone cannot localize new material inside a pre-existing clash.
            return 'changed_body_overlap_requires_review', originals
        return 'replacement_body_overlap', originals
    return 'new_or_increased_collision_envelope', originals


def trial_neighbourhood(index, changed, trials, regular, reference):
    if not reference and index.supports_trial(changed, trials):
        return by_owner(index.incident_contacts(changed, trials)), index.collisions(changed, trials, regular), None
    occurrences = tuple(trials.get(o.index, o) for o in index.scene.occurrences
                        if o.index in trials or o.index not in changed)
    trial = replace(index.scene, occurrences=occurrences)
    collisions = collision_pairs(trial, regular, moving=trials if len(trials) == 1 else None)
    after = by_owner(connection_contacts(trial))
    # A fallback matcher need not be pair-local. Check unchanged-to-unchanged
    # engagements too. Equal incident sites alone would miss a displaced claim.
    def stationary_seats(contacts):
        return Counter((i, own.feature_id, peer.index, other.feature_id)
                       for i, rows in contacts.items() if i not in changed
                       for own, peer, other, _ in rows if peer.index not in changed and i < peer.index)
    old, new = stationary_seats(index.contacts), stationary_seats(after)
    difference = None if old == new else dict(lost=list((old - new).elements()), gained=list((new - old).elements()))
    return after, collisions, difference


def assess(index, copies, target, regular, paths, steps, *, reference, trials=None):
    """Overlay every installed copy together, then report evidence per copy."""
    members = {group[0].index: tuple(o.index for o in group) for group in copies}
    changed = {i for pair in members.values() for i in pair}
    trials = {} if trials is None else trials
    before, rows = {}, {}
    decisions = []
    for group in copies:
        first = group[0]
        idx = first.index
        row = rows[idx] = dict(placement_paths=[paths[o.index] for o in group], caveats=[])
        old, issue = seats(group, index.contacts)
        before[idx] = old
        if not all(complete_ports(o) for o in group):
            issue = 'incomplete_member_connectors'
        if any(peer in changed for peer, _ in old):
            issue = 'interacting_members_or_copies'
        if issue:
            row['original_issue'] = issue
            decisions.append(('unassessed', issue))
        elif any(index.groups[idx] != index.groups[o.index] for o in group[1:]):
            row['boundary'] = 'joins_observed_components'
            decisions.append(('rejected', row['boundary']))
        else:
            local = index.section_components(paths[idx][:-1], steps[idx], paths, steps)
            if any(local[idx] != local[o.index] for o in group[1:]):
                row['boundary'] = 'separate_assemblies_at_build_step'
                decisions.append(('rejected', row['boundary']))
        new = replacement_inspection(index.library, first, target)
        if new is None or not complete_ports(new):
            row['replacement_issue'] = 'incomplete_replacement_geometry_or_connectors'
            decisions.append(('unassessed', row['replacement_issue']))
        elif first.occurrence.part_code.casefold() not in FAMILY:
            for item in (*group, new):
                code = item.occurrence.part_code.casefold()
                if code not in index.surface_checks:
                    index.surface_checks[code] = slope_matches(item)
                if not index.surface_checks[code]:
                    row['replacement_issue'] = 'incompatible_surface'
                    decisions.append(('rejected', row['replacement_issue']))
                    break
        if new is not None:
            trials[idx] = new

    if len(trials) == len(copies):
        after, collisions, remote_change = trial_neighbourhood(index, changed, trials, regular, reference)
        if remote_change:
            # This witness concerns the joint overlay of all copies.
            next(iter(rows.values()))['stationary_sites_changed'] = {
                change: [dict(first_path=paths[i], first_feature=f, second_path=paths[j], second_feature=g)
                         for i, f, j, g in edges] for change, edges in remote_change.items()}
            decisions.append(('rejected', 'stationary_sites_changed'))
        for idx, new in trials.items():
            row, old = rows[idx], before[idx]
            occupied, issue = seats((new,), after)
            if issue:
                if issue == 'ambiguous_occupation' and 'original_issue' not in row:
                    issue = 'new_competing_engagement'
                    decisions.append(('rejected', issue))
                else:
                    decisions.append(('unassessed', issue))
                row['replacement_issue'] = issue
            if 'original_issue' in row or 'replacement_issue' in row:
                continue
            difference = compare_sites(old, occupied, paths, row)
            if difference:
                row['site_difference'] = difference
                decisions.append(('rejected', difference))
            # The native matcher resolves competition within a pair. A preserved
            # peer feature may also have a claimant outside this proposed edit.
            if any(len(index.claimants[key]) > 1 for key in old):
                row['caveats'].append('competing_connector_claims')

        for hit in collisions:
            a, b = hit['instances']
            if not (a in trials or b in trials) or hit['status'] == 'oriented_bounds_separated':
                continue
            idx, peer = (a, b) if a in trials else (b, a)
            if hit['status'] == 'stud_zone_overlap_review_connections' and any(i == peer for i, _ in before[idx]):
                continue
            reason, originals = classify_overlap(index, hit, members, trials, regular)
            row = rows[idx]
            row.setdefault('collisions', []).append(dict(peer_path=paths[peer], comparison=reason,
                                                         before=originals, after=hit))
            if reason == 'existing_overlap_requires_review':
                if reason not in row['caveats']:
                    row['caveats'].append(reason)
            else:
                status = 'rejected' if reason == 'replacement_body_overlap' else 'unassessed'
                decisions.append((status, reason))

    evidence = list(rows.values())
    for severity in ('rejected', 'unassessed'):
        for status, reason in decisions:
            if status == severity:
                return status, reason, evidence
    if any(row['caveats'] for row in evidence):
        return 'conditional', 'review_required', evidence
    return 'accepted', 'occupied_sites_preserved', evidence


def validate_ldraw(path, parts):
    if path.suffix.casefold() != '.ldr':
        return validate_file(path, parts)
    raw = path.read_bytes()
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError:
        return validate_file(path, parts)
    model, diagnostics = validate_text(text, parts, name=path.name, raw=raw)
    errors = {d['code'] for d in diagnostics if d['severity'] == 'error'}
    if errors == {'assembly.mpd_required'}:
        # Use Nova's virtual FILE block and original-line mapping. Delivery packaging is
        # optional for a standalone LDR under inspection. Check all assembly rules again.
        model, scoped = validate_file(path, parts, section=path.name)
        return model, [d for d in diagnostics if d['code'].startswith('encoding.')] + scoped
    return model, diagnostics


def lint(path, parts, *, max_candidates=None, reference=False):
    path = Path(path)
    plan = None
    snapshots = []
    options = dict(detail="summary", contacts="all", on_connectivity=None if reference else snapshots.append,
                   indexed_contacts=not reference and version('pyldraw3') == '1.7.0')
    if path.suffix.casefold() == '.json':
        plan = load_plan(path)
        _, model, checked = build_checked(plan, parts, **options)
    elif path.suffix.casefold() in {'.mpd', '.ldr'}:
        model, diagnostics = validate_ldraw(path, parts)
        checked = check_model(model, parts, diagnostics, **options)
    else:
        raise ValueError('lint expects a Nova JSON plan, MPD or LDR')
    return lint_checked(path, model, parts, plan, checked, snapshots[0] if snapshots else None,
                        max_candidates=max_candidates, reference=reference)


def lint_checked(path, model, parts, plan, checked, baseline, *, max_candidates=None,
                 match_contacts=True, reference=False):
    """Assess the already validated model. Build validation owns its verdict and diagnostics."""
    report = dict(rule=RECTANGLE, physical_validity='not_proven', part_colour_availability='unknown',
                  caveat_descriptions=CAVEATS.copy(), validation={k: checked[k] for k in ('checks_passed', 'diagnostics')}, candidates=[],
                  counts=dict(accepted=0, conditional=0, rejected=0, unassessed=0), reasons={}, skipped_adjacencies=Counter(),
                  assessment_budget=max_candidates, budget_exhausted=False)
    if not checked['checks_passed']:
        return report
    if baseline is None and not reference:
        raise ValueError('Validated geometry snapshot unavailable')
    result = evaluate_runs(path, model, parts, plan, checked.get('source_map'), max_candidates, report,
                           baseline, match_contacts=match_contacts)
    geometry = checked['geometry']
    missing = geometry['occurrence_count'] - geometry['connection_coverage']['complete']
    incomplete = missing or result['counts']['unassessed'] or not match_contacts
    result['connector_coverage'] = dict(complete=geometry['occurrence_count'] - missing, incomplete=missing)
    result['coverage'].update(status='partial' if incomplete else 'complete', incomplete_connector_occurrences=missing)
    return result


def matched_index(baseline):
    """Complete an auto-mode snapshot only when the first contact-dependent proposal needs it."""
    frame_index = baseline.contact_index
    if baseline.contacts is None:
        scene = baseline.inspection
        frames = query_frames(scene)
        if version('pyldraw3') == '1.7.0':
            frame_index = FrameIndex(frames)
        contacts = connection_contacts(scene, frames=frames, generic_contacts=frame_index.contacts if frame_index else None)
        edges = ((c.first_occurrence.index, c.second_occurrence.index) for c in contacts)
        baseline = replace(baseline, frames=frames, contacts=contacts, contact_index=frame_index,
                           components=components([o.index for o in scene.occurrences], edges))
    return LintSceneIndex(baseline)


def evaluate_runs(path, model, parts, plan, source_map, max_candidates, report, baseline=None, *, match_contacts=True):
    """Enumerate proposals per definition and assess each against the original whole assembly."""
    regular = profiles()
    reference = baseline is None
    if reference:
        scene = inspect_connections(model, parts)
        _, library = physical_context(model, parts)
        contacts = connection_contacts(scene)
        edges = [(c.first_occurrence.index, c.second_occurrence.index) for c in contacts]
        partitions = components([item.index for item in scene.occurrences], edges)
        baseline = InspectedConnectivity(scene, library, contacts, partitions)
    scene = baseline.inspection
    index = None
    report['coverage'] = dict(contacts='validation' if baseline.contacts is not None else
                              'not_needed' if match_contacts else 'disabled')
    definitions = section_table(model)
    group_sections, rotation_steps = set(), {}
    for name, section in definitions.items():
        comments = [obj.to_ldraw().upper().split()[1:] for obj in section.objects
                    if isinstance(obj, (Comment, MetaCommand))]
        if any(words[:1] == ['ROTSTEP'] for words in comments):
            rotation_steps.update((id(piece), step.number) for step in section.iter_instruction_steps()
                                  for piece in step.added_pieces)
        for words in comments:
            if len(words) >= 2 and (words[0] in ('!LEOCAD', '!LDCAD') and words[1].startswith('GROUP')
                                    or words[:2] == ['MLCAD', 'BTG'] or words[0] == '!LPUB'):
                group_sections.add(name)
                break
    uses = defaultdict(lambda: defaultdict(dict))
    paths, steps, cache = {}, {}, {}
    for item in scene.occurrences:
        occ = item.occurrence
        indices = tuple(placement_path(occ, cache))
        paths[item.index] = indices
        steps[item.index] = rotation_steps.get(id(occ.piece), occ.source_step)
        if occ.part_code.casefold() in SUPPORTED and normalized(occ.reference) not in definitions:
            uses[occ.source_model.name][indices[:-1]][indices[-1]] = item
    report['occurrences'] = scene.occurrence_count
    report['eligible_occurrences'] = sum(len(members) for instances in uses.values() for members in instances.values())
    dependencies = PlanDependencies(plan) if plan else None
    families = Counter(SUPPORTED[o.occurrence.part_code.casefold()] for instances in uses.values()
                       for group in instances.values() for o in group.values())
    report['optimization_coverage'] = dict(supported=report['eligible_occurrences'],
                                           unsupported=scene.occurrence_count-report['eligible_occurrences'],
                                           families=dict(sorted(families.items())))
    choices = []
    assessed = 0
    for section, instances in sorted(uses.items()):
        members = next(iter(instances.values()))
        for run in discover(members, regular, report['skipped_adjacencies']):
            target = run.target
            copies = [tuple(instance[i] for i in run.members) for instance in instances.values()]
            locations = [source_location(item, path, source_map, steps[item.index]) for item in copies[0]]
            colour = locations[0]['colour']
            effective = sorted({colour_token(item.occurrence.colour) for group in copies for item in group}, key=str)
            status, reason, evidence = 'unassessed', None, []
            if any(loc['step'] != locations[0]['step'] for loc in locations[1:]):
                status, reason = 'rejected', 'different_build_steps'
            elif any(loc['colour'] != colour for loc in locations[1:]):
                status, reason = 'rejected', 'different_colour_bindings'
            elif any(code not in parts.colours_by_code for code in effective):
                reason = 'unknown_colour_definition'
            elif target['ref'] in definitions or parts.find_part(code=target['ref'][:-4]) is None:
                reason = 'no_library_replacement'
            elif group_sections and any(normalized(h.model.name) in group_sections
                                        for group in copies for h in group[0].occurrence.path):
                reason = 'authoring_group_metadata'
            elif plan:
                if any(normalized(h.model.name) not in dependencies.entries
                       for group in copies for h in group[0].occurrence.path):
                    reason = 'generated_or_imported_section'
                else:
                    reason = dependencies.constraint(normalized(section), locations)
                if reason == 'different_palette_bindings':
                    status = 'rejected'
            if reason is None:
                if not match_contacts:
                    reason = 'contacts_disabled'
                elif max_candidates is not None and assessed >= max_candidates:
                    reason = 'assessment_budget'
                    report['budget_exhausted'] = True
                else:
                    if index is None:
                        index = matched_index(baseline)
                        visibility = Visibility(index, regular)
                        if baseline.contacts is None:
                            report['coverage']['contacts'] = 'lint'
                    trials = {}
                    assessed += 1
                    status, reason, evidence = assess(index, copies, target, regular, paths, steps,
                                                      reference=reference, trials=trials)
            placement = dict(target, colour=locations[0].get('authored_colour', colour))
            if plan and 'id' in locations[0]:
                placement['id'] = locations[0]['id']
            candidate = dict(number=len(report['candidates'])+1, rule=run.rule, family=run.family,
                             status=status, reason=reason, section=section, placements=locations,
                             replacement=placement, effective_colours=effective,
                             affected_copies=len(copies), evidence=evidence)
            if reason == 'incompatible_surface':
                candidate['visual_impact'] = 'incompatible'
            if status in ('accepted', 'conditional'):
                candidate['parts_saved'] = (len(locations)-1) * len(copies)
                candidate['visual_impact'] = visibility.assess(run, instances.values(), evidence)
                candidate['caveats'] = sorted({c for row in evidence for c in row['caveats']})
                candidate['action'] = ('Consider replacing the first placement with the proposed placement and removing the '
                                       'remaining members. Check the seams against the brief, rebuild and compare renders.')
                if dependencies:
                    requests = dependencies.source_review(locations, copies[0], target, parts)
                    if requests:
                        candidate.update(status='conditional', reason='review_required', source_review=requests,
                                         geometry_status=status, action=CAVEATS['plan_dependencies'])
                        candidate['caveats'].append('plan_dependencies')
                        status = 'conditional'
                choices.append(Choice(run, candidate, trials, copies))
            report['candidates'].append(candidate)
            report['counts'][status] += 1
    report['rules'] = {rule: dict(Counter(c['status'] for c in report['candidates'] if c['rule'] == rule))
                       for rule in (RECTANGLE, SLOPE)}
    if report['rules'][SLOPE]:
        report['rule'] = 'design.merge-runs' if report['rules'][RECTANGLE] else SLOPE
    report['assessment_coverage'] = dict(discovered=len(report['candidates']), evaluated=assessed,
                                         decided=len(report['candidates']) - report['counts']['unassessed'])
    report['optimization'] = recommend(choices, scene.occurrence_count,
                                      lambda edits: combined_check(index, edits, paths, regular, reference))
    report['reasons'] = dict(sorted(Counter(row['reason'] for row in report['candidates']).items()))
    return report


def combined_check(index, edits, paths, regular, reference):
    """Compare simultaneous replacements, including contacts between two new parts."""
    members, trials, owners = {}, {}, {}
    for edit in edits:
        trials.update(edit.trials)
        for group in edit.copies:
            first = group[0].index
            members[first] = tuple(o.index for o in group)
            owners[first] = edit.number
    changed = {i: first for first, group in members.items() for i in group}
    if len(edits) == 1:
        count = sum(row['occupied_sites_after'] for row in edits[0].candidate['evidence'])
        return dict(status='checked', occupied_sites=count), []

    after, _, remote = trial_neighbourhood(index, set(changed), trials, regular, reference)
    if remote:
        return {}, [(set(owners.values()), 'stationary_sites_changed')]
    conflicts = []
    count = 0
    caveats = set()

    def remap(occupied):
        # A replaced peer may have new feature IDs. Match its endpoints by
        # physical site, retaining exact identities on all stationary peers.
        return {(changed[peer], tuple(site['peer']['position'])) if peer in changed else (peer, feature): site
                for (peer, feature), site in occupied.items()}

    for first, new in trials.items():
        old, _ = seats([index.original[i] for i in members[first]], index.contacts)
        occupied, issue = seats((new,), after)
        old_keys, new_keys = remap(old), remap(occupied)
        if len(old_keys) != len(old) or len(new_keys) != len(occupied):
            issue = 'ambiguous_occupation'
        row = dict(caveats=[])
        issue = issue or compare_sites(old_keys, new_keys, paths, row)
        caveats.update(row['caveats'])
        if issue:
            peers = {owners[changed[p]] for p, _ in old.keys() | occupied.keys() if p in changed}
            conflicts.append((peers | {owners[first]}, issue))
        # A contact between two replacements appears from both sides.
        count += sum(p not in trials or first < p for p, _ in occupied)
    # Only replacement-to-replacement geometry is new. The individual
    # trials already compared each stationary neighbour in this exact pose.
    joint = replace(index.scene, occurrences=tuple(trials[k] for k in sorted(trials)))
    for hit in collision_pairs(joint, regular):
        a, b = hit['instances']
        if hit['status'] == 'oriented_bounds_separated':
            continue
        if hit['status'] == 'stud_zone_overlap_review_connections' and any(
                peer.index == b for _, peer, _, _ in after[a]):
            continue
        reason, _ = classify_overlap(index, hit, members, trials, regular)
        if reason == 'existing_overlap_requires_review':
            caveats.add(reason)
        else:
            conflicts.append(({owners[a], owners[b]}, reason))
    return dict(status='checked', occupied_sites=count, caveats=sorted(caveats)), conflicts
