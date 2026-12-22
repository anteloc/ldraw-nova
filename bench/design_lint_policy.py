"""Read-only connector and support policy experiment. Run as python -m bench.design_lint_policy."""
import argparse
from collections import Counter, defaultdict, deque
from dataclasses import asdict, replace
from functools import cached_property
import hashlib
from itertools import combinations
import json
from pathlib import Path
import time
from unittest.mock import patch

import numpy as np

from ldraw_tools import design_lint as rule
from ldraw_tools.collision import collision_pairs
from ldraw_tools.common import get_parts, jsonable
from ldraw_tools.geometry import components
from ldraw_tools.lint_scene import LintSceneIndex

STUD = {'stud', 'stud_receptacle'}
SQUARE = 'nova:inscribed-stud-in-square-socket'
EPS = rule.EPS


def vector(v):
    return tuple(jsonable(v))


def near(a, b):
    return np.allclose(a, b, atol=EPS, rtol=0)


def feature_info(f):
    return dict(id=f.feature_id, kind=str(f.kind), role=str(f.role), at=vector(f.position),
                axis=vector(f.axis), frame=f.frame.rows, source=str(f.source), confidence=f.confidence,
                freedoms=sorted(map(str, f.freedoms)), square_adapter=SQUARE in f.provenance)


def incident(records):
    result = defaultdict(list)
    for c in records:
        a, b = c.first_occurrence, c.second_occurrence
        result[a.index].append((c.first, b, c.second, c))
        result[b.index].append((c.second, a, c.first, c))
    return result


def trustworthy_link(c):
    a, b = c.first, c.second
    return ({str(a.kind), str(b.kind)} == STUD and
            (str(c.status) == 'confirmed' or any(SQUARE in f.provenance for f in (a, b))) and
            rule.complete_ports(c.first_occurrence) and rule.complete_ports(c.second_occurrence) and
            near(vector(a.position), vector(b.position)) and near(vector(a.axis), -np.array(vector(b.axis))))


class StudyIndex(LintSceneIndex):
    def __init__(self, baseline):
        super().__init__(baseline)
        self.records = baseline.contacts
        self.incident = incident(self.records)
        self.graphs = {}

    @cached_property
    def stud_edges(self):
        sites = defaultdict(list)
        claims = Counter((item.index, feature.feature_id) for c in self.records
                         for item, feature in ((c.first_occurrence, c.first), (c.second_occurrence, c.second)))
        for c in self.records:
            if (claims[c.first_occurrence.index, c.first.feature_id] == 1 and
                    claims[c.second_occurrence.index, c.second.feature_id] == 1 and trustworthy_link(c)):
                f = c.first if str(c.first.kind) == 'stud' else c.second
                sites[c.first_occurrence.index, c.second_occurrence.index].append(
                    (vector(f.position), vector(f.axis), str(c.status) == 'confirmed'))
        edges = {}
        for pair, points in sites.items():
            # Two parallel, laterally separated studs constrain free rotation about one stud.
            double = confirmed = False
            for (p, a, ca), (q, b, cb) in combinations(points, 2):
                if near(np.cross(a, b), [0, 0, 0]) and np.linalg.norm(np.cross(np.subtract(p, q), a)) >= 20 - EPS:
                    double = True
                    confirmed |= ca and cb
            plain = all(self.original[i].occurrence.part_code.casefold() in rule.FAMILY for i in pair)
            edges[pair] = dict(single=True, braced=double, two_confirmed=confirmed,
                               two_plain=double and plain, plain_confirmed=plain and confirmed)
        return edges

    @cached_property
    def original_overlaps(self):
        return {tuple(sorted(h['instances'])): h for h in collision_pairs(self.scene, rule.profiles())
                if h['status'] != 'oriented_bounds_separated'}

    def path(self, a, b, paths, steps, through_step, strength):
        """Shortest same-owner stud path, with stable occurrence-ID tie breaking."""
        parent = paths[a][:-1]
        key = parent, through_step, strength
        if key not in self.graphs:
            nodes = {i for i in self.original if paths[i][:-1] == parent and steps[i] <= through_step}
            adjacent = defaultdict(list)
            for (i, j), criteria in self.stud_edges.items():
                if i in nodes and j in nodes and criteria[strength]:
                    adjacent[i].append(j)
                    adjacent[j].append(i)
            self.graphs[key] = adjacent
        previous = {a: None}
        pending = deque([a])
        while pending:
            i = pending.popleft()
            if i == b:
                route = []
                while i is not None:
                    route.append(i)
                    i = previous[i]
                return route[::-1]
            for j in sorted(self.graphs[key].get(i, ())):
                if j not in previous:
                    previous[j] = i
                    pending.append(j)
        return []


def grid_site(item, feature, regular):
    """Check an actual matched endpoint against the plain part's own stud lattice."""
    code = item.occurrence.part_code.casefold()
    if code not in rule.FAMILY:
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


def inspect_sites(items, records, regular, changed):
    rows = []
    for item in items:
        for own, peer, other, c in records[item.index]:
            checks = []
            if not grid_site(item, own, regular):
                checks.append('member_grid')
            if peer.occurrence.part_code.casefold() not in rule.FAMILY:
                checks.append('unlisted_peer')
            elif not grid_site(peer, other, regular):
                checks.append('peer_grid')
            if own.kind == other.kind:
                checks.append('same_kind')
            if not near(vector(own.position), vector(other.position)):
                checks.append('centres')
            if not near(vector(own.axis), -np.array(vector(other.axis))):
                checks.append('axes')
            rows.append(dict(member=item.index, peer=peer.index, own=feature_info(own), other=feature_info(other),
                             status=str(c.status), residual=asdict(c.residual), failed_grid_checks=checks,
                             internal_peer=peer.index in changed, complete_peer=rule.complete_ports(peer)))
    return rows


def key(row):
    peer = row['other']
    return row['peer'], peer['id'], peer['at']


def interface(before, after):
    """Match the unchanged site, then compare the occupied geometry on both sides."""
    problems = set()
    old, new = ({key(r): r for r in rows} for rows in (before, after))
    if len(old) != len(before) or len(new) != len(after):
        problems.add('duplicate_peer_claim')
    for rows in (before, after):
        # A single physical feature on a member claimed by several peers is ambiguous too.
        if len({(r['member'], r['own']['id']) for r in rows}) != len(rows):
            problems.add('duplicate_member_claim')
        for r in rows:
            a, b = r['own'], r['other']
            if r['internal_peer'] or not r['complete_peer'] or not a['id'] or not b['id']:
                problems.add('coverage_or_internal')
            if {a['kind'], b['kind']} != STUD or {a['role'], b['role']} != {'male', 'female'}:
                problems.add('non_stud_seat')
            if r['status'] != 'confirmed' and not (a['square_adapter'] or b['square_adapter']):
                problems.add('unreviewed_potential')
    if old.keys() != new.keys():
        problems.add('sites_changed')
    for k in old.keys() & new.keys():
        x, y = old[k], new[k]
        for side in ('own', 'other'):
            a, b = x[side], y[side]
            if (a['kind'] != b['kind'] or a['role'] != b['role'] or
                    not near(a['at'], b['at']) or not near(a['axis'], b['axis'])):
                problems.add('occupied_pose_changed')
            if a['freedoms'] != b['freedoms']:
                problems.add('changed_freedoms')
            if b['confidence'] < a['confidence'] - EPS:
                problems.add('weaker_confidence')
        if x['status'] == 'confirmed' and y['status'] != 'confirmed':
            problems.add('weaker_grade')
        for field in ('distance', 'axial_gap', 'alignment', 'roll_alignment', 'entry_face_gap', 'penetration'):
            a, b = x['residual'][field], y['residual'][field]
            if a != b and (a is None or b is None or abs(a - b) > EPS):
                problems.add('residual_changed')
    return sorted(problems)


def audit(index, copies, target, regular, paths, steps, verify):
    changed = {o.index for pair in copies for o in pair}
    new = {a.index: rule.replacement_inspection(index.library, a, target) for a, _ in copies}
    if any(v is None for v in new.values()):
        return dict(unavailable=True)
    full_trial = replace(index.scene, occurrences=tuple(new.get(o.index, o) for o in index.scene.occurrences
                                                       if o.index in new or o.index not in changed))
    def full_results():
        contacts = rule.connection_contacts(full_trial)
        hits = [h for h in collision_pairs(full_trial, regular) if new.keys() & set(h['instances'])]
        return contacts, hits

    if index.supports_trial(changed, new):
        contacts = index.incident_contacts(changed, new)
        hits = [h for h in index.collisions(changed, new, regular) if new.keys() & set(h['instances'])]
    else:
        contacts, hits = full_results()
        contacts = [c for c in contacts if {c.first_occurrence.index, c.second_occurrence.index} & new.keys()]
    component_check = None
    if verify:
        full, all_hits = full_results()
        assert list(contacts) == [c for c in full if {c.first_occurrence.index, c.second_occurrence.index} & new.keys()]
        assert hits == all_hits
        nodes = [o.index for o in full_trial.occurrences]
        edges = [(c.first_occurrence.index, c.second_occurrence.index) for c in full]
        surviving = set(nodes) - new.keys()
        def partition(groups):
            return {frozenset(set(g) & surviving) for g in groups if set(g) & surviving}
        local_edges = [(c.first_occurrence.index, c.second_occurrence.index) for c in index.records
                       if not changed.intersection((c.first_occurrence.index, c.second_occurrence.index))]
        local_edges.extend((c.first_occurrence.index, c.second_occurrence.index) for c in contacts)
        assert partition(components(nodes, local_edges)) == partition(components(nodes, edges))
        original = defaultdict(list)
        for i, g in index.groups.items():
            original[g].append(i)
        component_check = partition(original.values()) == partition(components(nodes, edges))

    occupied = incident(contacts)
    results, collision_vetoes = [], []
    for a, b in copies:
        old = inspect_sites((a, b), index.incident, regular, changed)
        after = inspect_sites((new[a.index],), occupied, regular, new)
        supports = [{r['peer'] for r in old if r['member'] == o.index and r['own']['kind'] == 'stud_receptacle'}
                    for o in (a, b)]
        shared = any(paths[i][:-1] == paths[a.index][:-1] and steps[i] <= steps[a.index]
                     for i in supports[0] & supports[1])
        predicates = {'shared': shared, 'global': index.groups[a.index] == index.groups[b.index]}
        tops = [{r['peer'] for r in old if r['member'] == o.index and r['own']['kind'] == 'stud'}
                for o in (a, b)]
        predicates['above'] = any(paths[i][:-1] == paths[a.index][:-1] and steps[i] <= steps[a.index]
                                  for i in tops[0] & tops[1])
        routes = {}
        for strength in ('single', 'braced', 'two_confirmed', 'two_plain', 'plain_confirmed', 'finished'):
            horizon = float('inf') if strength == 'finished' else steps[a.index]
            routes[strength] = index.path(a.index, b.index, paths, steps, horizon,
                                          'braced' if strength == 'finished' else strength)
            predicates[strength] = bool(routes[strength])
        issues = interface(old, after)
        if not all(rule.complete_ports(x) for x in (a, b, new[a.index])):
            issues.append('member_coverage')
        # Include competing occupancy from unchanged parts on each unchanged peer feature.
        for r in old + after:
            claims = [q.index for f, q, _, _ in index.incident[r['peer']]
                      if f.feature_id == r['other']['id'] and q.index not in changed]
            if claims:
                r['other_claimants'] = sorted(set(claims))
                if 'external_competition' not in issues:
                    issues.append('external_competition')
        peers = {r['peer'] for r in old}
        for h in hits:
            if a.index not in h['instances'] or h['status'] == 'oriented_bounds_separated':
                continue
            other = next(i for i in h['instances'] if i != a.index)
            if h['status'] != 'stud_zone_overlap_review_connections' or other not in peers:
                original = [index.original_overlaps[edge] for member in (a.index, b.index)
                            if (edge := tuple(sorted((member, other)))) in index.original_overlaps]
                collision_vetoes.append(dict(h, original=original, peer=other))
        results.append(dict(members=[a.index, b.index], supports=[sorted(s) for s in supports],
                            support=predicates, routes=routes, before=old, after=after, issues=sorted(issues)))
    for side in ('before', 'after'):
        owners = defaultdict(set)
        for i, copy in enumerate(results):
            for row in copy[side]:
                owners[row['peer'], row['other']['id']].add(i)
        competing = {i for group in owners.values() if len(group) > 1 for i in group}
        for i in competing:
            issues = results[i]['issues']
            if 'cross_copy_competition' not in issues:
                issues.append('cross_copy_competition')
    return dict(copies=results, vetoes=collision_vetoes, verified=verify, partition_equal=component_check)


def decisions(study, current):
    # Each option is an extension of the current rule. Preserve previously accepted cases.
    copies = study['copies'] if study and not study.get('unavailable') else []
    eligible = bool(copies) and not study['vetoes'] and all(
        not copy['issues'] and copy['support']['global'] for copy in copies)
    grid_failures = {check for copy in copies for side in ('before', 'after')
                     for row in copy[side] for check in row['failed_grid_checks']}
    connector_ok = {'grid': not grid_failures, 'peer': grid_failures <= {'unlisted_peer'}, 'native': True}
    policies = {}
    for support in ('shared', 'above', 'plain_confirmed', 'two_plain', 'two_confirmed',
                    'braced', 'single', 'finished', 'global'):
        supported = all(copy['support']['shared'] or copy['support'][support] for copy in copies)
        for connector, matched in connector_ok.items():
            policies[f'{connector}/{support}'] = current == 'accepted' or (eligible and matched and supported)
    return policies


def run(path, oracle):
    baseline_assess = rule.assess
    studies = {}
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    parts = get_parts()
    observed = {}
    def sample(index, copies, target, regular, paths, steps, **kwargs):
        original = baseline_assess(index, copies, target, regular, paths, steps, **kwargs)
        if len(copies[0]) != 2 or target['ref'][:-4] not in rule.FAMILY:
            return original
        a = copies[0][0]
        addr = '/'.join(map(str, paths[a.index])) + '+' + str(paths[copies[0][1].index][-1])
        study = audit(index, copies, target, regular, paths, steps, oracle == {'all'} or addr in oracle)
        if not observed:
            for i, o in index.original.items():
                p = o.occurrence
                observed[i] = dict(ref=p.reference, description=o.local.description, path=paths[i],
                                   section=p.source_model.name, line=p.source_line, step=steps[i],
                                   colour=p.colour.code, at=vector(p.position), matrix=p.matrix.rows)
        studies[tuple(tuple(paths[x.index]) for x in copies[0])] = (addr, study)
        return original
    with patch.object(rule, 'LintSceneIndex', StudyIndex), patch.object(rule, 'assess', sample):
        baseline = rule.lint(path, parts, max_candidates=100000)
    rows = []
    pairs = (c for c in baseline['candidates'] if len(c['placements']) == 2 and c['rule'] == rule.RECTANGLE)
    for n, c in enumerate(pairs, 1):
        ev = c['evidence']
        addr, study = (studies[tuple(map(tuple, ev[0]['placement_paths']))] if ev and 'placement_paths' in ev[0]
                       else (None, None))
        locations = [dict(x) for x in c['placements']]
        for x in locations:
            source = Path(x['file'])
            if source.is_absolute() and source.is_relative_to(Path.cwd()):
                x['file'] = str(source.relative_to(Path.cwd()))
        rows.append(dict(number=n, address=addr, placements=locations, replacement=c['replacement'],
                         status=c['status'], reason=c['reason'], study=study, policies=decisions(study, c['status'])))
    assert not (oracle - {'all'} - {c['address'] for c in rows}), 'Unknown oracle address'
    assert digest == hashlib.sha256(path.read_bytes()).hexdigest()
    return dict(input=str(path), sha256=digest, validation_passed=baseline['validation']['checks_passed'],
                occurrences=observed, candidates=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', type=Path)
    parser.add_argument('--oracle', default='', help='Comma-separated candidate addresses, or all')
    args = parser.parse_args()
    start = time.perf_counter()
    report = run(args.model, set(filter(None, args.oracle.split(','))))
    report['wall_seconds'] = time.perf_counter() - start
    print(json.dumps(report, separators=(',', ':'), allow_nan=False))


if __name__ == '__main__':
    main()
