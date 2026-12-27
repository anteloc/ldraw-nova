"""How much of a model a person can build: the parts that are not placed correctly, those that need them, and the steps.

A part is not placed correctly when it
- overlaps another part, floats or sits off its studs, or moves under gravity: all three from ldraw-mujoco's check;
- is locked: no order of building steps puts it in place, not even in a group with others.

For the last one the model is taken apart, as in assembly planning by disassembly: along each direction, parts that
cannot move without each other stay together, and every such group is taken apart further. A group that comes apart in
no direction cannot be put together either. The answer is a lower bound, so that it raises no false alarm: only studs,
pins and axles hold here, and only square bricks, plates and tiles block the way.

`check_steps` follows the steps that are in the file; building_order.py writes them.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
import json
import math

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

from .collision import ROUNDING, oriented_box

PARALLEL = math.cos(math.radians(2))
SLIDING = {'pin', 'pin_hole', 'axle', 'axle_hole'}
LIFTS, FAR = (4, 8, 24), 1e6  # LDU: off a stud, over a plate or a brick; and out of any model
GROUND = 0.0002  # m, as the checker's 0.5 LDU
PLATE, STUD = 8, 4.2  # LDU: the body of a plate; and how far studs, or a part without a known body, reach into the next
STEP = 10  # Parts or submodels that one step may add: 90% of the steps in 174 official sets have no more
KEYS = 100  # Parts of a locked group that are tried as the one to remove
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


def obstacles(contacts, boxes):
    """For each direction, pairs i, j of parts that say: i cannot move that way without j.

    Two lists of them: the pairs that a joint holds, and all, with those where j is in the way.
    """
    joints = [(part, holder, axis.x, axis.y, axis.z, slides) for part, holder, axis, slides in _joints(contacts) if part != holder]
    table = np.array(joints, float).reshape(-1, 6)
    part, holder, slides = table[:, 0].astype(int), table[:, 1].astype(int), table[:, 5] > 0
    axes = table[:, 2:5] / np.linalg.norm(table[:, 2:5], axis=1, keepdims=True).clip(1e-9)
    directions = [np.eye(3)[k] for k in (1, 0, 2)]
    for axis in np.unique(axes.round(3), axis=0):
        if all(abs(axis @ known) < PARALLEL for known in directions):
            directions.append(axis / np.linalg.norm(axis))
    square, low, high = boxes
    held, ways = [], []
    for direction in directions:  # The opposite direction has the same pairs the other way round
        along = axes @ direction
        off, back = along > PARALLEL, along < -PARALLEL
        across = ~off & ~back
        pairs = [(part[across], holder[across]), (holder[across], part[across]),
                 (holder[off & ~slides], part[off & ~slides]), (part[back & ~slides], holder[back & ~slides])]
        held.append(np.unique(np.concatenate([np.stack(p, axis=1) for p in pairs]), axis=0))
        k = int(np.abs(direction).argmax())
        if abs(direction[k]) > PARALLEL and len(square):
            ahead = low[None, :, k] >= high[:, None, k] - ROUNDING
            for m in {0, 1, 2} - {k}:
                ahead &= (low[:, None, m] < high[None, :, m] - 1) & (low[None, :, m] < high[:, None, m] - 1)
            first, second = np.nonzero(ahead)
            ways.append(np.concatenate([held[-1], np.stack([square[first], square[second]], axis=1)]))
        else:
            ways.append(held[-1])
    return held, ways


def slides_out(moving, others, held, boxes):
    """Whether these parts can be lifted off their studs a little and then moved sideways, past the others."""
    square, low, high = boxes
    count = max(max(moving), max(others)) + 1
    ours, theirs = (np.isin(np.arange(count), list(parts)) for parts in (moving, others))
    kept = square[square < count]
    mine, rest = np.flatnonzero(ours[kept]), np.flatnonzero(theirs[kept])

    def clear(start, end):
        """Nothing is in the space that the moving parts pass through."""
        inside = (np.minimum(start[0], end[0])[:, None] < high[rest] - 1) & (np.maximum(start[1], end[1])[:, None] > low[rest] + 1)
        return not (inside.all(axis=2) & ~nested).any()

    here = low[mine], high[mine]
    nested = ((here[0][:, None] < high[rest] - 1) & (here[1][:, None] > low[rest] + 1)).all(axis=2)
    for k, direction in enumerate((1, 0, 2)):
        for sign in (1, -1):
            first, second = held[k][:, ::sign].T
            known = (first < count) & (second < count)
            if (ours[first[known]] & theirs[second[known]]).any():
                continue
            for lift in LIFTS:
                off = [corner + sign * lift * np.eye(3)[direction] for corner in here]
                if not clear(here, off):
                    break
                if any(clear(off, [corner + way * np.eye(3)[m] for corner in off])
                       for m in {0, 1, 2} - {direction} for way in (FAR, -FAR)):
                    return True
    return False


def locked_groups(parts, held, ways, boxes):
    """Groups of these parts that cannot be put together in any order, from their `obstacles`."""
    graphs = [_groups(max(parts, default=0) + 1, pairs[(pairs <= max(parts, default=0)).all(axis=1)], strong=True)[0] for pairs in ways]
    todo, locked = [np.array(parts)] if len(parts) > 1 else [], []
    while todo:
        group = todo.pop()
        for graph in graphs:
            pieces, label = connected_components(graph[group][:, group], directed=True, connection='strong')
            if pieces > 1:
                order = np.argsort(label, kind='stable')
                todo += [group[piece] for piece in np.split(order, np.flatnonzero(np.diff(label[order])) + 1) if len(piece) > 1]
                break
        else:
            out = next((part for part in group if slides_out([part], group[group != part], held, boxes)), None)
            if out is None:
                locked.append(sorted(group.tolist()))
            elif len(group) > 2:
                todo.append(group[group != out])
    return sorted(locked, key=lambda group: (-len(group), group))


@dataclass
class Relations:
    """What holds the parts of a model and what is in their way, by their number in the order of the file."""
    occurrences: list
    paths: list  # The line of the file that places each part, after those of the submodels it is in
    joined: np.ndarray  # Pairs of parts
    held: list  # From `obstacles`
    ways: list
    boxes: tuple  # Of the square bricks, plates and tiles
    low: np.ndarray  # The corners of every part
    high: np.ndarray


def relations(path, parts):
    from .connection_adapter import connection_contacts, query_frames
    from .contact_index import FrameIndex
    from .document import physical_context
    from .geometry import inspect_model, profiles
    from .technic import curate
    from .validation import validate_file
    model, parts = physical_context(validate_file(path, parts, assembly=True)[0], parts)
    inspection = curate(inspect_model(model, parts, occurrences=list(model.iter_occurrences(include_steps=True))))
    frames = query_frames(inspection)
    contacts = connection_contacts(inspection, frames=frames, generic_contacts=FrameIndex(frames).contacts)
    boxes = _square_boxes(inspection.occurrences, profiles())
    corners = [[(end.x, end.y, end.z) for end in (item.bounds.min, item.bounds.max)] if item.bounds else np.zeros((2, 3))
               for item in inspection.occurrences]
    low, high = np.array(corners, float).reshape(-1, 2, 3).transpose(1, 0, 2)
    low[boxes[0]], high[boxes[0]] = boxes[1], boxes[2]
    joined = {tuple(sorted((c.first_occurrence.index, c.second_occurrence.index))) for c in contacts}
    return Relations([item.occurrence for item in inspection.occurrences],
                     [tuple(item.attribution.source_line_path) for item in inspection.occurrences],
                     np.array(sorted(joined), int).reshape(-1, 2), *obstacles(contacts, boxes), boxes, low, high)


def file_steps(text):
    """(section, step) of every line that places something, by its number."""
    places, section, step = {}, '', 0
    for number, line in enumerate(text.splitlines(), 1):
        words = line.split(maxsplit=2)
        if words[:2] == ['0', 'FILE']:
            section, step = words[2].strip().casefold(), 0
        elif words[:1] == ['0'] and words[1:2] in (['STEP'], ['ROTSTEP']):
            step += 1
        elif words[:1] == ['1']:
            places[number] = section, step
    return places


class Copies:
    """Each pair of related parts belongs to the smallest submodel with both in it, as a pair of the things it places.

    So every submodel is a problem of its own, solved in one of its copies.
    """

    def __init__(self, paths):
        ids = {(): 0}
        self.chain = np.full((len(paths), max(map(len, paths), default=0) + 2), -1)
        self.chain[:, 0] = 0
        for i, path in enumerate(paths):
            for k in range(1, len(path) + 1):
                self.chain[i, k] = ids.setdefault(path[:k], len(ids))
        self.ids = ids

    def pairs(self, related):
        """(submodel, first, second) of pairs of parts, as numbers of `ids`."""
        first, second = self.chain[related[:, 0]], self.chain[related[:, 1]]
        depth = (first != second).argmax(axis=1)
        rows = np.arange(len(related))
        found = np.stack([first[rows, depth - 1], first[rows, depth], second[rows, depth]], axis=1)[(first != second).any(axis=1)]
        return np.unique(found, axis=0)


def split_by_submodel(found):
    cuts = np.flatnonzero(np.diff(found[:, 0])) + 1
    return {int(piece[0, 0]): piece[:, 1:] for piece in np.split(found, cuts) if len(piece)}


def neighbours(pairs):
    table = defaultdict(set)
    for first, second in pairs.tolist():
        table[first].add(second)
    return table


def both_ways(pairs):
    """The obstacles of one direction and of its opposite."""
    return neighbours(pairs), neighbours(pairs[:, ::-1])


def free(thing, present, ways):
    return any(way.get(thing, frozenset()).isdisjoint(present) for way in ways)


def stuck(new, present, ways, slides):
    """What cannot join the rest of `present` in one step: not one after the other, and not put together first."""
    present, left, stays = set(present), set(new), set()
    while left:
        off = {next((thing for thing in left if free(thing, present, ways)), None)}
        if None in off:
            off = next(filter(None, (_moves_with(thing, left, present, way) for thing in left for way in ways)), None)
            if off:
                stays |= stuck(off, off, ways, slides)
            else:
                off = {next((thing for thing in left if slides(thing, present - {thing})), None)}
                if None in off:
                    return stays | left
        left -= off
        present -= off
    return stays


def _moves_with(thing, allowed, present, way):
    """Everything that must move with a thing, if all of it is allowed to and something stays."""
    group, todo = {thing}, [thing]
    while todo:
        for other in way.get(todo.pop(), ()):
            if other in present and other not in group:
                if other not in allowed:
                    return None
                group.add(other)
                todo.append(other)
    return group if len(group) < len(present) else None


def downwards(occurrence, depth):
    """Which way is down in the submodel at this depth of the path, seen from the whole model."""
    matrix = np.eye(3)
    for item in occurrence.path[:depth]:
        matrix = matrix @ np.asarray(item.piece.matrix.rows, float)
    return matrix[:, 1]


def key_part(group, known):
    """The part of a locked group without which the most of the others come apart."""
    near = lambda lists: [pairs[np.isin(pairs, group).all(axis=1)] for pairs in lists]
    held, ways = near(known.held), near(known.ways)
    left = lambda part: sum(map(len, locked_groups([other for other in group if other != part], held, ways, known.boxes)))
    return min(group[:KEYS], key=left)


def follow(steps, joint, ways, lowest, slides):
    """(blocked, loose) things of the steps of a model or submodel, when a person follows them.

    Loose: not joined to where its group began, nor standing on the table, although the finished model holds it.
    """
    whole, group = {}, {}
    blocked, loose, present, table = [], [], set(), -math.inf

    def top(groups, thing):
        while groups[thing] != thing:
            groups[thing] = thing = groups[groups[thing]]
        return thing

    for groups in whole, group:
        groups.update((thing, thing) for step in steps for thing in step)
    for thing in whole:
        for other in joint.get(thing, ()):
            whole[top(whole, other)] = top(whole, thing)
    first, bottom, begun = {}, dict(lowest), set()
    for step in steps:
        present.update(step)
        blocked += stuck(step, present, ways, slides)
        for thing in step:
            first[thing] = top(whole, thing) not in begun
            begun.add(top(whole, thing))
            table = max(table, lowest[thing])
        for thing in step:
            for other in joint.get(thing, frozenset()) & present:
                one, two = top(group, thing), top(group, other)
                if one != two:
                    group[two] = one
                    first[one], bottom[one] = first[one] or first[two], max(bottom[one], bottom[two])
        loose += [thing for thing in step if not first[top(group, thing)] and bottom[top(group, thing)] < table - 1]
    return blocked, loose


def hidden(low, high, down):
    """Which things of one step, in building order, nobody sees in it: flat ones with half of a broad face under others.

    What lies on top of them counts, and what goes on later from any side.
    """
    size, covered = high - low, np.zeros(len(low), bool)
    top = int(np.abs(down).argmax())
    later = np.triu(np.ones((len(low), len(low)), bool), 1)
    for axis in range(3):
        flat = size[:, axis] <= PLATE + STUD
        if not flat.any():
            continue
        across = [m for m in range(3) if m != axis]
        shared = np.minimum(high[:, None], high[None])[..., across] - np.maximum(low[:, None], low[None])[..., across]
        area = shared.clip(0).prod(axis=2) / size[:, across].prod(axis=1).clip(1)[:, None]
        for gap, side in (low[None, :, axis] - high[:, None, axis], 1), (low[:, None, axis] - high[None, :, axis], -1):
            counts = np.abs(gap) <= STUD
            if axis != top or side * down[top] > 0:
                counts &= later
            covered |= flat & ((area * counts).sum(axis=1) >= 0.5)
    return covered


def check_steps(text, known):
    """Whether a person can follow the steps in a file: counts, and the lines of what cannot be placed in its step.

    `hidden` has flat parts that others of their step cover: harder to see, but 6% of the steps in official sets do it too.
    Only the whole model has loose parts. How firm a submodel is depends on how it is held, and it may well be in pieces
    until the model around it holds it: that is so in 28 of 80 official sets.
    """
    places, copies = file_steps(text), Copies(known.paths)
    homes = {}  # The first copy of each submodel, with its parts
    for i, path in enumerate(known.paths):
        for k in range(len(path)):
            home = homes.setdefault(places[path[k]][0], (path[:k], i, defaultdict(list)))
            if home[0] == path[:k]:
                home[2][path[k]].append(i)
    joins = split_by_submodel(copies.pairs(known.joined))
    ways = [split_by_submodel(copies.pairs(pairs)) for pairs in known.ways]
    none, report = np.zeros((0, 2), int), dict(steps=0, largest=0, blocked=[], loose=[], hidden=[])
    for prefix, sample, things in homes.values():
        home, ids = copies.ids[prefix], {copies.ids[(*prefix, line)]: line for line in things}
        joint = joins.get(home, none)
        joint = neighbours(np.concatenate([joint, joint[:, ::-1]]))
        floor = downwards(known.occurrences[sample], len(prefix))
        reach = depths(known, floor)
        steps = defaultdict(list)
        for line, thing in sorted((line, thing) for thing, line in ids.items()):
            steps[places[line][1]].append(thing)
        blocked, loose = follow(
            [step for _, step in sorted(steps.items())], joint,
            [way for pairs in ways for way in both_ways(pairs.get(home, none))],
            {thing: reach[things[line]].max() for thing, line in ids.items()},
            lambda thing, others: slides_out(things[ids[thing]], [part for other in others for part in things[ids[other]]],
                                             known.held, known.boxes))
        report['blocked'] += [ids[thing] for thing in blocked]
        report['loose'] += [ids[thing] for thing in loose if not prefix]
        for step in steps.values():
            corners = [np.array([known.low[things[ids[thing]]].min(axis=0) for thing in step]),
                       np.array([known.high[things[ids[thing]]].max(axis=0) for thing in step])]
            report['hidden'] += [ids[step[k]] for k in np.flatnonzero(hidden(*corners, floor))]
        report['steps'] += len(steps)
        report['largest'] = max(report['largest'], *map(len, steps.values()))
    return report


def depths(known, floor):
    """How far down each part reaches, for this direction of down."""
    return np.maximum(known.low * floor, known.high * floor).sum(axis=1)


def inspect(path, parts):
    """What the check of ldraw-mujoco does not tell about a model file: joined pairs, locked groups and steps."""
    known = relations(path, parts)
    locked = locked_groups(range(len(known.paths)), known.held, known.ways, known.boxes)
    return dict(joined=known.joined.tolist(), locked=locked, keys=[key_part(group, known) for group in locked],
                steps=check_steps(path.read_text(encoding='utf-8-sig'), known))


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


def measure(folder, found, *, steps=False):
    """The counts for metrics.md and the title blocks, from what `inspect` found and the folder of reports that ldraw-mujoco wrote.

    With `steps`, those of the file count too: only `finalize` makes them fit to be followed.
    """
    joined, locked = found['joined'], found['locked']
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
    place = lambda i: dict(part=occurrences[i]['reference'], section=occurrences[i]['source_path'][-1]['section'],
                           line=occurrences[i]['source_path'][-1]['line'])
    return dict(parts=count, misplaced=len(misplaced), misplaced_percent=math.ceil(10 * share * len(misplaced) - 1e-9) / 10,
                overlapping=len(wrong['overlapping']), unattached=len(wrong['unattached']),
                falling=len(wrong['falling']) if simulated else None, locked=len(wrong['locked']), dependent=len(dependent),
                unlock=[place(i) for i in found['keys']], steps=found['steps'] if steps else None,
                marks=_marks(occurrences, misplaced), apart=len(apart - misplaced), buildable=good, buildable_percent=math.floor(10 * share * good + 1e-9) / 10,
                misplaced_parts=[dict(part=part, count=len(lines), section=section, lines=sorted(set(lines))[:LINES], why=why)
                                 for (part, section, why), lines in list(listed.items())[:LISTED]])


def locked_error(report):
    """The diagnostic for parts that fit where they are, but cannot get there."""
    keys = ' and '.join(f"{key['part']} ({key['section']} line {key['line']})" for key in report['unlock'][:3])
    return dict(code='buildability.locked', severity='error', count=report['locked'],
                message=f"{report['locked']} parts lock each other out: each one fits where it is, but no order of building steps "
                        f'puts them together. Remove or replace {keys} first: that frees the most of the others. '
                        'Or turn one joint of the loop to the direction of the others.',
                placements=[dict(path=f"{row['section']} line {line}", part=row['part']) for row in report['misplaced_parts']
                            if REASONS['locked'] in row['why'] for line in row['lines']])


def steps_problem(report):
    """The warning for steps that a person cannot follow, or None."""
    steps = report['steps']
    if not steps['blocked'] and not steps['loose'] and steps['largest'] <= STEP:
        return None
    lines = lambda name: f" (lines {', '.join(map(str, steps[name][:LINES]))}{' …' if len(steps[name]) > LINES else ''})" if steps[name] else ''
    return dict(code='buildability.steps', severity='warning', count=len(steps['blocked']) + len(steps['loose']),
                message=f"Some building steps are hard to follow: when their turn comes, {len(steps['blocked'])} parts or submodels are "
                        f"blocked{lines('blocked')} and {len(steps['loose'])} attach to nothing{lines('loose')}; the largest step adds "
                        f"{steps['largest']}. Run finalize, which orders the steps; "
                        'what is left after that needs a change of the design.')


LIMITS = ('Computed from the model by its final review. It does not cover how strongly bricks grip, room for fingers, '
          'curved parts in the way of others, or whether a part is sold in its colour.')


def percent(value):
    return f'{value:g}%'


def summary(report):
    """The result in a few words, to follow "Estimated buildability: "."""
    steps = f" in {report['steps']['steps']:,} steps" if report.get('steps') else ''
    return (f"{percent(report['buildable_percent'])}{steps}, estimated misplaced parts: {report['misplaced']:,} of {report['parts']:,} "
            f"({percent(report['misplaced_percent'])})")


def section(report):
    """The section of metrics.md that `deliver` writes; its last line is LIMITS."""
    if not report:
        return f'## Estimated buildability\n\nNot checked: this version of the model has no final review that got this far.\n\n{LIMITS}\n'
    rows = [('**Estimated misplaced parts**', report['misplaced'], report['misplaced_percent']),
            *((f'- {text}', report[name], None) for name, text in REASONS.items()),
            ('**Held only by those parts**', report['dependent'], None),
            ('**Estimated buildability**', report['buildable'], report['buildable_percent'])]
    lines = ['## Estimated buildability', '', 'Only building the model for real can prove that it can be built.', '', f"| Of {report['parts']:,} parts | Parts | Share |", '|---|---|---|']
    for name, count, share in rows:
        shown = 'not simulated: fix the parts above first' if count is None else f'{count:,}'
        share = '' if count is None else percent(share if share is not None else math.ceil(1000 * count / max(report['parts'], 1) - 1e-9) / 10)
        lines.append(f'| {name} | {shown} | {share} |')
    if report['misplaced']:
        lines += ['', 'A part can have more than one fault. The simulation ends when the first parts move, so more could fall.']
    if steps := report.get('steps'):
        hard = len(steps['blocked']) + len(steps['loose'])
        lines += ['', f"The model file has {steps['steps']:,} building steps, each with at most {steps['largest']} parts or submodels. "
                  + (f'{hard:,} of these are blocked, or attach to nothing, when their step comes.' if hard
                     else 'Nothing is blocked or left unattached when its step comes.')]
    if report['apart']:
        lines += ['', f"{report['apart']:,} parts only stand or lie there: no stud, pin or hinge joins them to the rest."]
    if report['misplaced']:
        lines += ['', '| Estimated misplaced parts | Parts | Submodel | Lines in the MPD file | Why |', '|---|---|---|---|---|']
        for row in report['misplaced_parts']:
            places = ', '.join(map(str, row['lines'])) + (' …' if row['count'] > len(row['lines']) else '')
            lines.append(f"| {row['part']} | {row['count']} | {row['section']} | {places} | {row['why']} |")
        if more := report['misplaced'] - sum(row['count'] for row in report['misplaced_parts']):
            lines.append(f'| Others | {more:,} | | | |')
    return '\n'.join([*lines, '', LIMITS, ''])
