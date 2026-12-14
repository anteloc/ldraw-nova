"""Read-only design suggestions. A shared edge proposes a pair; only evidence can accept it."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import replace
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
from .lint_scene import LintSceneIndex, by_owner
from .placement import clean
from .validation import validate_file, validate_text
from .workflow import build_checked, check_model

RULE = 'design.merge-rectangular'
CAVEATS = {
    'existing_overlap_requires_review': 'A previously overlapping neighbour still overlaps the replacement bounds. '
                                        'The available overlap measurements have not increased. Inspect material clearance.',
    'weaker_contact_evidence': 'The occupied interface is geometrically equivalent, but the matcher reports lower '
                               'confidence or a lower contact grade. Review the before and after sites.',
    'potential_contact': 'At least one occupied site relies on a potential connector match. Check the mating surfaces.',
    'competing_connector_claims': 'Another original part also claims an occupied peer feature. Check exclusive occupancy.',
}
# Explicit admission: rectangular-parts.json also describes masonry and ribbed parts.
PLAIN = {
    'brick': '3001 3002 3003 3004 3005 3007 3008 3009 3010 3622',
    'plate': '3020 3021 3022 3023b 3024 3710 3666 3460 3034 3031 3032 3036 3623 3795 60479',
    'tile': '3068b 3070b 3069b 63864 2431 6636 4162 87079 69729',
}
FAMILY = {code: family for family, codes in PLAIN.items() for code in codes.split()}
QUARTER = np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
EPS = 1e-4


def adjacent_pairs(members, regular, skipped):
    """Match full edges in section-local space, including sideways courses."""
    targets = {}
    for code, family in FAMILY.items():
        p = regular[code]
        targets[family, p['x_studs'], p['z_studs']] = code, False
        if p['x_studs'] != p['z_studs']:
            targets[family, p['z_studs'], p['x_studs']] = code, True
    edges = defaultdict(list)
    for ordinal, item in members.items():
        occ = item.occurrence
        piece, code = occ.piece, occ.part_code.casefold()
        profile = regular[code]
        origin = np.array(jsonable(piece.position))
        rotation = np.array(piece.matrix.rows)
        normal = rotation[:, 1]
        sizes = np.array([profile['x_studs'], profile['z_studs']])
        for axis, column in enumerate((0, 2)):
            outward = rotation[:, column]
            span = rotation[:, 2 - column] * sizes[1 - axis] * 10
            for sign in (-1, 1):
                face = sign * outward
                centre = origin + face * sizes[axis] * 10
                ends = sorted(tuple(np.round(point, 4)) for point in (centre - span, centre + span))
                key = (FAMILY[code], *ends)
                for other, old_face, old_normal, width in edges[key]:
                    if not (np.allclose(face, -old_face, atol=EPS, rtol=0)
                            and np.allclose(normal, old_normal, atol=EPS, rtol=0)):
                        continue
                    size = sizes.copy()
                    size[axis] += width
                    target = targets.get((FAMILY[code], *size))
                    if target:
                        ref, turn = target
                        at = origin + face * width * 10
                        yield other, ordinal, dict(ref=ref + '.dat', at=clean(at),
                                                   matrix=clean(rotation @ QUARTER if turn else rotation))
                    else:
                        skipped['no_reviewed_rectangle'] += 1
                edges[key].append((ordinal, face, normal, sizes[axis]))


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


def plan_constraint(plan, items, locations):
    """A local absolute recipe is safe only when all affected authored interfaces are understood."""
    sections = {normalized(s['name']): s for s in plan['sections']}
    affected = {normalized(h.model.name) for item in items for h in item.occurrence.path}
    if not affected <= sections.keys():
        return 'generated_or_imported_section'
    entries = [e for s in sections.values() for step in s['steps'] for e in step]
    if any('mirror' in e for e in entries):
        return 'mirrored_plan'
    for name in affected:
        section = sections[name]
        if section.get('structure') or section.get('mechanism'):
            return 'declared_contract'
    if not all('id' in loc for loc in locations):
        return 'generated_placement'
    owner = sections[normalized(locations[0]['section'])]
    direct = {e['id']: e for step in owner['steps'] for e in step}
    pair = [direct.get(loc['id'], {}) for loc in locations]
    for location, entry in zip(locations, pair):
        if entry:
            location['authored_colour'] = entry['colour']
    if not all('at' in e and 'repeat' not in e for e in pair):
        return 'derived_placement'
    if pair[0]['colour'] != pair[1]['colour']:
        return 'different_palette_bindings'
    # A nested snap can select by ordinal, and flex/structure can name deeper paths.
    # Until those are recompiled, withhold recipes in affected dynamic contexts.
    for name in affected:
        for step in sections[name]['steps']:
            for entry in step:
                if 'at' not in entry:
                    return 'dependent_placement_context'
    return None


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


def assess(index, copies, target, regular, paths, steps, *, reference):
    """Overlay every installed copy together, then report evidence per copy."""
    members = {a.index: (a.index, b.index) for a, b in copies}
    changed = {i for pair in members.values() for i in pair}
    trials, before, rows = {}, {}, {}
    decisions = []
    for first, second in copies:
        idx = first.index
        row = rows[idx] = dict(placement_paths=[paths[idx], paths[second.index]], caveats=[])
        old, issue = seats((first, second), index.contacts)
        before[idx] = old
        if not all(complete_ports(o) for o in (first, second)):
            issue = 'incomplete_member_connectors'
        if any(peer in changed for peer, _ in old):
            issue = 'interacting_members_or_copies'
        if issue:
            row['original_issue'] = issue
            decisions.append(('unassessed', issue))
        elif index.groups[idx] != index.groups[second.index]:
            row['boundary'] = 'joins_observed_components'
            decisions.append(('rejected', row['boundary']))
        else:
            local = index.section_components(paths[idx][:-1], steps[idx], paths, steps)
            if local[idx] != local[second.index]:
                row['boundary'] = 'separate_assemblies_at_build_step'
                decisions.append(('rejected', row['boundary']))
        new = replacement_inspection(index.library, first, target)
        if new is None or not complete_ports(new):
            row['replacement_issue'] = 'incomplete_replacement_geometry_or_connectors'
            decisions.append(('unassessed', row['replacement_issue']))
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
    options = dict(detail="summary", contacts="all", on_connectivity=None if reference else snapshots.append)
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
    report = dict(rule=RULE, physical_validity='not_proven', part_colour_availability='unknown',
                  caveat_descriptions=CAVEATS.copy(), validation={k: checked[k] for k in ('checks_passed', 'diagnostics')}, candidates=[],
                  counts=dict(accepted=0, conditional=0, rejected=0, unassessed=0), reasons={}, skipped_adjacencies=Counter(),
                  assessment_budget=max_candidates, budget_exhausted=False)
    if not checked['checks_passed']:
        return report
    if baseline is None and not reference:
        raise ValueError('Validated geometry snapshot unavailable')
    result = merge_rectangular(path, model, parts, plan, checked.get('source_map'), max_candidates, report,
                               baseline, match_contacts=match_contacts)
    geometry = checked['geometry']
    missing = geometry['occurrence_count'] - geometry['connection_coverage']['complete']
    incomplete = missing or result['counts']['unassessed'] or not match_contacts
    result['coverage'].update(status='partial' if incomplete else 'complete', incomplete_connector_occurrences=missing)
    return result


def matched_index(baseline):
    """Complete an auto-mode snapshot only when the first contact-dependent proposal needs it."""
    if baseline.contacts is None:
        scene = baseline.inspection
        frames = query_frames(scene)
        contacts = connection_contacts(scene, frames=frames)
        edges = ((c.first_occurrence.index, c.second_occurrence.index) for c in contacts)
        baseline = replace(baseline, frames=frames, contacts=contacts,
                           components=components([o.index for o in scene.occurrences], edges))
    return LintSceneIndex(baseline)


def merge_rectangular(path, model, parts, plan, source_map, max_candidates, report, baseline=None, *, match_contacts=True):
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
        if occ.part_code.casefold() in FAMILY and normalized(occ.reference) not in definitions:
            uses[occ.source_model.name][indices[:-1]][indices[-1]] = item
    report['occurrences'] = scene.occurrence_count
    report['eligible_occurrences'] = sum(len(members) for instances in uses.values() for members in instances.values())
    assessed = 0
    for section, instances in sorted(uses.items()):
        members = next(iter(instances.values()))
        for a, b, target in adjacent_pairs(members, regular, report['skipped_adjacencies']):
            copies = [(instance[a], instance[b]) for instance in instances.values()]
            locations = [source_location(item, path, source_map, steps[item.index]) for item in copies[0]]
            colour = locations[0]['colour']
            effective = sorted({colour_token(item.occurrence.colour) for pair in copies for item in pair}, key=str)
            status, reason, evidence = 'unassessed', None, []
            if locations[0]['step'] != locations[1]['step']:
                status, reason = 'rejected', 'different_build_steps'
            elif locations[1]['colour'] != colour:
                status, reason = 'rejected', 'different_colour_bindings'
            elif any(code not in parts.colours_by_code for code in effective):
                reason = 'unknown_colour_definition'
            elif target['ref'] in definitions or parts.find_part(code=target['ref'][:-4]) is None:
                reason = 'no_library_replacement'
            elif group_sections and any(normalized(h.model.name) in group_sections
                                        for first, _ in copies for h in first.occurrence.path):
                reason = 'authoring_group_metadata'
            elif plan:
                reason = plan_constraint(plan, [pair[0] for pair in copies], locations)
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
                        if baseline.contacts is None:
                            report['coverage']['contacts'] = 'lint'
                    assessed += 1
                    status, reason, evidence = assess(index, copies, target, regular, paths, steps,
                                                      reference=reference)
            placement = dict(target, colour=locations[0].get('authored_colour', colour))
            if plan and 'id' in locations[0]:
                placement['id'] = locations[0]['id']
            candidate = dict(status=status, reason=reason, section=section, placements=locations,
                             replacement=placement, effective_colours=effective,
                             affected_copies=len(copies), evidence=evidence)
            if status in ('accepted', 'conditional'):
                candidate['caveats'] = sorted({c for row in evidence for c in row['caveats']})
                candidate['action'] = ('Consider replacing the first placement with the proposed placement and removing the '
                                       'second. This removes their shared seam. Review any caveats and validate the edited model.')
            report['candidates'].append(candidate)
            report['counts'][status] += 1
    report['reasons'] = dict(sorted(Counter(row['reason'] for row in report['candidates']).items()))
    return report
