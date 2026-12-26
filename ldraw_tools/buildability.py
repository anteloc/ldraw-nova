"""How much of a model a person can build: the parts that are not placed correctly, and those that need them.

A part is not placed correctly when it
- overlaps another part, floats or sits off its studs, or moves under gravity: all three from ldraw-mujoco's check;
- is locked: no order of building steps puts it in place, not even in a group with others.

For the last one the model is taken apart, as in assembly planning by disassembly: along each direction, parts that
cannot move without each other stay together, and every such group is taken apart further. A group that comes apart in
no direction cannot be put together either. The answer is a lower bound, so that it raises no false alarm: only studs,
pins and axles hold here, and only square bricks, plates and tiles block the way.
"""
from __future__ import annotations

from collections import defaultdict
import json
import math

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

from .collision import ROUNDING, oriented_box

PARALLEL = math.cos(math.radians(2))
SLIDING = {'pin', 'pin_hole', 'axle', 'axle_hole'}
GROUND = 0.0002  # m, as the checker's 0.5 LDU
LISTED, LINES = 20, 5  # Rows in the list of misplaced parts, and lines of the model in each
REASONS = {'overlapping': 'overlaps another part', 'unattached': 'floats or sits off its studs',
           'falling': 'moves under gravity', 'locked': 'no building order puts it in place'}


def _groups(count, edges, *, strong=False):
    """Arrays of indices that the edges join; with `strong`, only those that need each other both ways."""
    first, second = np.array(edges, dtype=int).reshape(-1, 2).T
    graph = coo_matrix((np.ones(len(first), np.int8), (first, second)), shape=(count, count)).tocsr()
    return graph, connected_components(graph, directed=strong, connection='strong' if strong else 'weak')[1]


def _joints(contacts):
    """(part, holder, axis, slides) of every stud, pin and axle joint: the part comes off its holder along the axis."""
    for contact in contacts:
        ends = {str(contact.first.kind): (contact.first, contact.first_occurrence.index),
                str(contact.second.kind): (contact.second, contact.second_occurrence.index)}
        if ends.keys() == {'stud', 'stud_receptacle'}:
            (stud, holder), (_, part) = ends['stud'], ends['stud_receptacle']
            yield part, holder, stud.axis, False
        elif len(ends) == 2 and ends.keys() <= SLIDING:
            (port, holder), (_, part) = ends.values()
            yield part, holder, port.axis, True


def _square_boxes(occurrences, profiles):
    """(indices, low corners, high corners) of the bricks, plates and tiles that stand square to the axes."""
    rows = []
    for item in occurrences:
        profile = profiles.get(item.occurrence.part_code.casefold())
        box = oriented_box(item, profile) if profile else None
        if box and np.allclose(np.abs(box[1]).max(axis=0), 1, atol=1e-3):
            reach = np.abs(box[1]) @ box[2]
            rows.append((item.index, *(box[0] - reach), *(box[0] + reach)))
    table = np.array(rows, float).reshape(-1, 7)
    return table[:, 0].astype(int), table[:, 1:4], table[:, 4:]


def locked_groups(count, contacts, boxes):
    """Groups of parts that cannot be put together in any order. An edge i, j says: i cannot move without j."""
    joints = [(part, holder, axis.x, axis.y, axis.z, slides) for part, holder, axis, slides in _joints(contacts) if part != holder]
    table = np.array(joints, float).reshape(-1, 6)
    part, holder, slides = table[:, 0].astype(int), table[:, 1].astype(int), table[:, 5] > 0
    axes = table[:, 2:5] / np.linalg.norm(table[:, 2:5], axis=1, keepdims=True).clip(1e-9)
    directions = [np.eye(3)[k] for k in (1, 0, 2)]
    for axis in np.unique(axes.round(3), axis=0):
        if all(abs(axis @ known) < PARALLEL for known in directions):
            directions.append(axis / np.linalg.norm(axis))
    square, low, high = boxes
    graphs = []
    for direction in directions:  # The opposite direction gives the same groups
        along = axes @ direction
        off, back = along > PARALLEL, along < -PARALLEL
        across = ~off & ~back
        edges = [(part[across], holder[across]), (holder[across], part[across]),
                 (holder[off & ~slides], part[off & ~slides]), (part[back & ~slides], holder[back & ~slides])]
        k = int(np.abs(direction).argmax())
        if abs(direction[k]) > PARALLEL and len(square):
            ahead = low[None, :, k] >= high[:, None, k] - ROUNDING
            for m in {0, 1, 2} - {k}:
                ahead &= (low[:, None, m] < high[None, :, m] - 1) & (low[None, :, m] < high[:, None, m] - 1)
            first, second = np.nonzero(ahead)
            edges.append((square[first], square[second]))
        graphs.append(_groups(count, np.concatenate([np.stack(e, axis=1) for e in edges]), strong=True)[0])
    todo, locked = [np.arange(count)] if count > 1 else [], []
    while todo:
        group = todo.pop()
        for graph in graphs:
            pieces, label = connected_components(graph[group][:, group], directed=True, connection='strong')
            if pieces > 1:
                order = np.argsort(label, kind='stable')
                todo += [group[piece] for piece in np.split(order, np.flatnonzero(np.diff(label[order])) + 1) if len(piece) > 1]
                break
        else:
            locked.append(sorted(group.tolist()))
    return sorted(locked, key=lambda group: (-len(group), group))


def inspect(path, parts):
    """(joined pairs, locked groups) of a model file: what the check of ldraw-mujoco does not tell."""
    from .connection_adapter import connection_contacts
    from .document import physical_context
    from .geometry import inspect_model, profiles
    from .technic import curate
    from .validation import validate_file
    model, parts = physical_context(validate_file(path, parts, assembly=True)[0], parts)
    inspection = curate(inspect_model(model, parts, occurrences=list(model.iter_occurrences(include_steps=True))))
    contacts = connection_contacts(inspection)
    return ([(c.first_occurrence.index, c.second_occurrence.index) for c in contacts],
            locked_groups(inspection.occurrence_count, contacts, _square_boxes(inspection.occurrences, profiles())))


def _marks(occurrences, misplaced):
    """The numbers of the misplaced parts for the sheets: in the whole model under "", and in each submodel under its name."""
    first, marks = {}, defaultdict(set)
    for occurrence in occurrences:  # In the order of the file, so the parts of one copy of a submodel follow each other
        copy = ()
        for step in occurrence['source_path']:
            start = first.setdefault(copy, occurrence['index'])
            if occurrence['index'] in misplaced:
                marks[step['section'].casefold() if copy else ''].add(occurrence['index'] - start)
            copy += ((step['section'], step['line']),)
    return {name: sorted(numbers) for name, numbers in marks.items()}


def measure(folder, joined, locked):
    """The counts for metrics.md and the title blocks, from `inspect` and the folder of reports that ldraw-mujoco wrote."""
    check, imported = (json.loads((folder / name).read_text(encoding='utf-8')) for name in ('check.json', 'import.json'))
    occurrences = imported['occurrences']
    count, index = len(occurrences), {o['id']: o['index'] for o in occurrences}
    parent = {body['name']: body['parent'] for body in imported['bodies']}

    def root(name):
        while parent[name] is not None:
            name = parent[name]
        return name

    clusters = defaultdict(list)
    for occurrence in occurrences:
        clusters[root(occurrence['body'])].append(occurrence['index'])
    stages, wrong, apart = check['stages'], {name: set() for name in REASONS}, set()
    wrong['overlapping'] = {index[part['id']] for pair in stages['interference']['pairs'] for part in pair['parts']}
    ranked = sorted(clusters.values(), key=lambda c: (-len(c), c[0]))  # The order of the report
    for cluster, reported in zip(ranked, stages['support']['clusters'], strict=True):
        if reported['status'] in ('misaligned', 'floating'):
            wrong['unattached'].update(cluster)
        elif reported['status'] != 'main':
            apart.update(cluster)
    wrong['locked'] = {part for group in locked for part in group}
    # A part out of place makes others fall, so only a model without one says what falls by itself.
    moved = stages['hold']['moved_parts']
    simulated = not wrong['overlapping'] and not wrong['unattached'] and (stages['hold']['holds'] or bool(moved))
    if simulated:
        wrong['falling'] = {index[part['id']] for part in moved}
    misplaced = set().union(*wrong.values())
    links = [([index[i] for i in pair], link['kind']) for link in imported['links'] for pair in link['parts']]
    _, rigid = _groups(count, [pair for pair, kind in links if kind == 'rigid'])
    down = np.isin(rigid, rigid[list(wrong['falling'])]) if wrong['falling'] else np.zeros(count, bool)
    # What stands without the misplaced parts: every group that still reaches the ground.
    left = [pair for pair in [*joined, *(pair for pair, _ in links)] if misplaced.isdisjoint(pair)]
    _, group = _groups(count, left)
    ground = min((o['bounds_m'][0][2] for o in occurrences), default=0) + GROUND
    standing = {group[o['index']] for o in occurrences if o['index'] not in misplaced and o['bounds_m'][0][2] <= ground}
    if ranked and not stages['support']['clusters'][0]['grounded']:  # It rests on others, such as wheels: keep its largest group
        standing.add(np.bincount([group[i] for i in ranked[0] if i not in misplaced] or [0]).argmax())
    dependent = {i for i in range(count) if i not in misplaced and (down[i] or i not in apart and group[i] not in standing)}
    share = 100 / count if count else 0
    good = count - len(misplaced) - len(dependent)
    listed = defaultdict(list)  # (part, section, reasons) -> the lines of the model file
    for occurrence in sorted(occurrences, key=lambda o: o['index'] not in wrong['locked']):
        if occurrence['index'] in misplaced:
            place = occurrence['source_path'][-1]
            why = ', '.join(text for name, text in REASONS.items() if occurrence['index'] in wrong[name])
            listed[occurrence['reference'], place['section'], why].append(place['line'])
    return dict(parts=count, misplaced=len(misplaced), misplaced_percent=math.ceil(10 * share * len(misplaced) - 1e-9) / 10,
                overlapping=len(wrong['overlapping']), unattached=len(wrong['unattached']),
                falling=len(wrong['falling']) if simulated else None, locked=len(wrong['locked']), dependent=len(dependent),
                marks=_marks(occurrences, misplaced), apart=len(apart - misplaced), buildable=good, buildable_percent=math.floor(10 * share * good + 1e-9) / 10,
                misplaced_parts=[dict(part=part, count=len(lines), section=section, lines=sorted(set(lines))[:LINES], why=why)
                                 for (part, section, why), lines in list(listed.items())[:LISTED]])


def locked_error(report):
    """The diagnostic for parts that fit where they are, but cannot get there."""
    return dict(code='buildability.locked', severity='error', count=report['locked'],
                message=f"{report['locked']} parts lock each other out: each one fits where it is, but no order of building steps "
                        'puts them together. Remove one joint of the loop, or turn it to the direction of the others.',
                placements=[dict(path=f"{row['section']} line {line}", part=row['part']) for row in report['misplaced_parts']
                            if REASONS['locked'] in row['why'] for line in row['lines']])


LIMITS = ('Computed from the model by its final review. It does not cover how strongly bricks grip, room for fingers, '
          'curved parts in the way of others, or whether a part is sold in its colour.')


def percent(value):
    return f'{value:g}%'


def summary(report):
    """The result in a few words."""
    if not report['misplaced']:
        return f"{percent(report['buildable_percent'])} can be built as designed, all {report['parts']:,} parts are placed correctly"
    return (f"{percent(report['buildable_percent'])} can be built as designed, {report['misplaced']:,} of {report['parts']:,} parts "
            f"({percent(report['misplaced_percent'])}) are not placed correctly")


def section(report):
    """The section of metrics.md that `deliver` writes; its last line is LIMITS."""
    if not report:
        return f'## Buildability\n\nNot checked: this version of the model has no final review that got this far.\n\n{LIMITS}\n'
    rows = [('**Not placed correctly**', report['misplaced'], report['misplaced_percent']),
            *((f'- {text}', report[name], None) for name, text in REASONS.items()),
            ('**Held only by those parts**', report['dependent'], None),
            ('**Can be built as designed**', report['buildable'], report['buildable_percent'])]
    lines = ['## Buildability', '', f"| Of {report['parts']:,} parts | Parts | Share |", '|---|---|---|']
    for name, count, share in rows:
        shown = 'not simulated: fix the parts above first' if count is None else f'{count:,}'
        share = '' if count is None else percent(share if share is not None else math.ceil(1000 * count / max(report['parts'], 1) - 1e-9) / 10)
        lines.append(f'| {name} | {shown} | {share} |')
    if report['misplaced']:
        lines += ['', 'A part can have more than one fault. The simulation ends when the first parts move, so more could fall.']
    if report['apart']:
        lines += ['', f"{report['apart']:,} parts only stand or lie there: no stud, pin or hinge joins them to the rest."]
    if report['misplaced']:
        lines += ['', '| Not placed correctly | Parts | Submodel | Lines in the MPD file | Why |', '|---|---|---|---|---|']
        for row in report['misplaced_parts']:
            places = ', '.join(map(str, row['lines'])) + (' …' if row['count'] > len(row['lines']) else '')
            lines.append(f"| {row['part']} | {row['count']} | {row['section']} | {places} | {row['why']} |")
        if more := report['misplaced'] - sum(row['count'] for row in report['misplaced_parts']):
            lines.append(f'| Others | {more:,} | | | |')
    return '\n'.join([*lines, '', LIMITS, ''])
