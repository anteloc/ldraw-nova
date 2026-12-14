"""Read-only design suggestions. A shared edge proposes a pair; only evidence can accept it."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import replace
from pathlib import Path

import numpy as np
from ldraw import Matrix, Model, Piece, Vector
from ldraw.lines import Comment, MetaCommand

from .builder import load_plan
from .collision import collision_pairs
from .common import jsonable, normalized
from .connection_adapter import connection_contacts
from .connectivity import inspect_connections, placement_path
from .document import physical_context, section_table
from .geometry import InspectedConnectivity, components, geometry_complete, profiles
from .lint_scene import LintSceneIndex, by_owner
from .placement import clean
from .validation import validate_file, validate_text
from .workflow import build_checked, check_model

RULE = 'design.merge-rectangular'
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


def grid_site(item, feature, regular):
    """Check an actual matched endpoint against the plain part's own stud lattice."""
    code = item.occurrence.part_code.casefold()
    if code not in FAMILY:
        return False
    p = regular[code]
    socket = feature.kind.value == 'stud_receptacle'
    if not socket and (feature.kind.value != 'stud' or not p['studs']):
        return False
    matrix = np.asarray(item.occurrence.matrix.rows)
    pos = matrix.T @ (np.array(jsonable(feature.position)) - jsonable(item.occurrence.position))
    indices = pos[[0, 2]] / 20 + (np.array([p['x_studs'], p['z_studs']]) - 1) / 2
    return (abs(pos[1] - (p['height'] if socket else 0)) <= EPS
            and np.allclose(indices, indices.round(), atol=EPS / 20, rtol=0)
            and all(0 <= i < n for i, n in zip(indices.round(), (p['x_studs'], p['z_studs'])))
            and np.allclose(jsonable(feature.axis), matrix[:, 1] * (1 if socket else -1), atol=EPS, rtol=0))


def seats(items, contacts, regular):
    """Key occupied seats by the unchanged peer, feature and position, across differing moulds."""
    occupied, supports = {}, []
    for item in items:
        support = set()
        for own, peer, other, status in contacts[item.index]:
            if not complete_ports(peer):
                return {}, [], 'incomplete_peer_connectors'
            if not (grid_site(item, own, regular) and grid_site(peer, other, regular)
                    and own.kind != other.kind
                    and np.allclose(jsonable(own.position), jsonable(other.position), atol=EPS, rtol=0)
                    and np.allclose(jsonable(own.axis), -np.array(jsonable(other.axis)), atol=EPS, rtol=0)):
                return {}, [], 'unverified_mating_site'
            # Only the reviewed square underside adaptation may supply a potential seat.
            if status != 'confirmed' and not any('nova:inscribed-stud-in-square-socket' in f.provenance
                                                 for f in (own, other)):
                return {}, [], 'unverified_potential_contact'
            key = (peer.index, other.feature_id, tuple(clean(jsonable(other.position), 5)))
            if key in occupied:
                return {}, [], 'ambiguous_occupation'
            occupied[key] = status
            if own.kind.value == 'stud_receptacle':
                support.add(peer.index)
        supports.append(support)
    return occupied, supports, None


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


def assess(index, copies, target, regular, paths, steps, *, reference):
    """Compare every use of a definition. All nonmembers keep the original index and world pose."""
    changed = {item.index for pair in copies for item in pair}
    trials, before = {}, {}
    evidence = []
    for first, second in copies:
        row = dict(placement_paths=[paths[first.index], paths[second.index]])
        evidence.append(row)
        if not all(complete_ports(item) for item in (first, second)):
            return 'unassessed', 'incomplete_member_connectors', evidence
        old, supports, problem = seats((first, second), index.contacts, regular)
        if problem:
            return 'unassessed', problem, evidence
        if any(peer in changed for peer, _, _ in old):
            return 'unassessed', 'interacting_members_or_copies', evidence
        row.update(occupied_sites_before=len(old), supports=[[paths[i] for i in sorted(ids)] for ids in supports])
        if all(supports) and index.groups[first.index] != index.groups[second.index]:
            return 'rejected', 'joins_observed_components', evidence
        common = supports[0] & supports[1]
        if not common:
            return 'unassessed', 'no_shared_stud_support', evidence
        if not any(paths[i][:-1] == paths[first.index][:-1]
                   and steps[i] <= steps[first.index] for i in common):
            return 'unassessed', 'support_outside_section_or_later_step', evidence
        new = replacement_inspection(index.library, first, target)
        if new is None or not complete_ports(new):
            return 'unassessed', 'incomplete_replacement_geometry_or_connectors', evidence
        before[first.index] = old
        trials[first.index] = new
        row['shared_supports'] = [paths[i] for i in sorted(common)]
    if not reference and index.supports_trial(changed, trials):
        after = by_owner(index.incident_contacts(changed, trials))
        collisions = index.collisions(changed, trials, regular)
    else:
        occurrences = (trials.get(o.index, o) for o in index.scene.occurrences
                       if o.index in trials or o.index not in changed)
        trial = replace(index.scene, occurrences=tuple(occurrences))
        after = by_owner(connection_contacts(trial))
        collisions = collision_pairs(trial, regular, moving=trials if len(trials) == 1 else None)
    for row, (idx, new) in zip(evidence, trials.items()):
        occupied, _, problem = seats((new,), after, regular)
        if problem:
            return 'unassessed', problem, evidence
        old = before[idx]
        row.update(occupied_sites_after=len(occupied), lost_sites=len(old.keys() - occupied.keys()),
                   gained_sites=len(occupied.keys() - old.keys()))
        row['sites'] = []
        for key in sorted(old.keys() | occupied.keys()):
            peer, feature, position = key
            row['sites'].append(dict(peer_path=paths[peer], feature=feature, world_ldu=position,
                                     before=old.get(key), after=occupied.get(key)))
        if old.keys() != occupied.keys():
            return 'rejected', 'occupied_sites_changed', evidence
        if any(old[k] == 'confirmed' and occupied[k] != 'confirmed' for k in old):
            return 'unassessed', 'weaker_contact_evidence', evidence
        row.update(potential_before=sum(s == 'potential' for s in old.values()),
                   potential_after=sum(s == 'potential' for s in occupied.values()))
    for hit in collisions:
        a, b = hit['instances']
        if a not in trials and b not in trials:
            continue
        if hit['status'] == 'oriented_bounds_separated':
            continue
        idx, peer = (a, b) if a in trials else (b, a)
        if hit['status'] == 'rectangular_body_overlap':
            evidence.append(dict(collision=hit, peer_path=paths[peer]))
            return 'rejected', 'replacement_body_overlap', evidence
        if hit['status'] != 'stud_zone_overlap_review_connections' or not any(k[0] == peer for k in before[idx]):
            evidence.append(dict(collision=hit, peer_path=paths[peer]))
            return 'unassessed', 'unexplained_collision_envelope', evidence
    # Each old pair already shares an unchanged support. Equal incident sites in
    # every copy preserve the neighbours of its contraction. Unchanged pairs keep
    # their edges, so no unchanged component can split or join another here.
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


def lint(path, parts, *, max_candidates=100, reference=False):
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
    report = dict(rule=RULE, physical_validity='not_proven', part_colour_availability='unknown',
                  validation={k: checked[k] for k in ('checks_passed', 'diagnostics')}, candidates=[],
                  counts=dict(accepted=0, rejected=0, unassessed=0), reasons={}, skipped_adjacencies=Counter(),
                  assessment_budget=max_candidates, budget_exhausted=False)
    if not checked['checks_passed']:
        return report
    return merge_rectangular(path, model, parts, plan, checked.get('source_map'), max_candidates, report,
                             snapshots[0] if snapshots else None)


def merge_rectangular(path, model, parts, plan, source_map, max_candidates, report, baseline=None):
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
    index = LintSceneIndex(baseline)
    scene = index.scene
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
                if assessed >= max_candidates:
                    reason = 'assessment_budget'
                    report['budget_exhausted'] = True
                else:
                    assessed += 1
                    status, reason, evidence = assess(index, copies, target, regular, paths, steps,
                                                      reference=reference)
            placement = dict(target, colour=locations[0].get('authored_colour', colour))
            if plan and 'id' in locations[0]:
                placement['id'] = locations[0]['id']
            candidate = dict(status=status, reason=reason, section=section, placements=locations,
                             replacement=placement, effective_colours=effective,
                             affected_copies=len(copies), evidence=evidence)
            if status == 'accepted':
                candidate['action'] = ('Replace the first placement in its section with the proposed placement '
                                       'and remove the second. This removes their shared seam.')
            report['candidates'].append(candidate)
            report['counts'][status] += 1
    report['reasons'] = dict(sorted(Counter(row['reason'] for row in report['candidates']).items()))
    return report
