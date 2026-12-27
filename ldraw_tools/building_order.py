"""Building steps that a person can follow, for a finished model whose steps a generator wrote.

Divide and conquer: each submodel is a problem of its own, solved once, the innermost ones first. It is taken apart one
thing at a time, a thing being a part or a smaller submodel, and the reverse of that is the building order. Parts that
keep a submodel from coming off move up into the model around it. No part changes its place, colour or turn.

What is in the way does not depend on how a submodel is held, so that decides. Whether a submodel is firm does, so that
is no reason to change it: only the whole model must stay joined, and gravity is left to the hold check of the review.
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field, replace
import heapq
from pathlib import PurePosixPath

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

from . import buildability
from .buildability import PLATE, STEP, STUD, both_ways, depths, follow, hidden, neighbours, slides_out
from .common import normalized

PIECE = 6  # Things from which a piece that moves up becomes a submodel of its own
TANGLED = 0.25  # A submodel that must give up more of its things than this is taken up whole
CELL = 160  # LDU: things as high as each other go in area by area
AHEAD = 60  # How far a step looks ahead for more that goes with it
METAS = ('!', 'BFC', 'BUFEXCHG', 'GHOST', 'GROUP', 'MLCAD', 'SYNTH', 'CLEAR', 'PAUSE', 'SAVE', 'WRITE', 'PRINT')


@dataclass(eq=False)
class Placement:
    """A line that places something, with the comments above it."""
    origin: tuple  # The lines that placed it in the file as it was; more than one if it moved up
    comments: list
    colour: str
    position: np.ndarray
    matrix: np.ndarray
    reference: str
    line: str = ''  # As it was in the file, unless it moved

    @classmethod
    def read(cls, number, line, comments):
        words = line.split(None, 14)
        numbers = np.array(words[2:14], float)
        return cls((number,), comments, words[1], numbers[:3], numbers[3:].reshape(3, 3), words[14].strip(), line)

    def inside(self, outer):
        """The same thing placed directly where the submodel `outer` is."""
        return Placement(outer.origin + self.origin, self.comments, outer.colour if self.colour == '16' else self.colour,
                         outer.position + outer.matrix @ self.position, outer.matrix @ self.matrix, self.reference)

    def lines(self):
        numbers = [f'{value:.9f}'.rstrip('0').rstrip('.') for value in (*self.position, *self.matrix.ravel())]
        moved = ' '.join(['1', self.colour, *('0' if number == '-0' else number for number in numbers), self.reference])
        return [*self.comments, self.line or moved]


@dataclass(eq=False)
class Section:
    """A submodel, or the main model, as steps of placements between the other lines of its block."""
    name: str
    header: list
    steps: list
    footer: list
    fixed: bool = False  # It holds lines that depend on their order: it stays as it is
    before: int = 0  # Things in it at first
    given: int = 0  # Things that moved up out of it

    @property
    def things(self):
        return [thing for step in self.steps for thing in step]


@dataclass
class Document:
    sections: dict  # In the order of the file; a str for a block that places nothing, such as an embedded part
    root: str
    changed: set = field(default_factory=set)

    @classmethod
    def read(cls, text):
        blocks, sections = [], {}
        for number, line in enumerate(text.splitlines(), 1):
            if line.split()[:2] == ['0', 'FILE'] or not blocks:
                blocks.append([])
            blocks[-1].append((number, line))
        for block in blocks:
            title = block[0][1].split(None, 2)
            name = title[2].strip() if title[:2] == ['0', 'FILE'] else ''
            section = None if name.casefold().endswith('.dat') else cls.section(name, block)
            sections[normalized(name)] = section or '\n'.join(line for _, line in block)
        return cls(sections, next(iter(sections)))

    @staticmethod
    def section(name, block):
        kinds = [line.split()[:1] for _, line in block]
        if ['1'] not in kinds:
            return None
        start = kinds.index(['1'])
        while block[start - 1][1].split()[:2] == ['0', '//']:
            start -= 1
        end = len(block) - kinds[::-1].index(['1'])
        steps, comments, fixed = [[]], [], False
        for number, line in block[start:end]:
            words = line.split()
            if words[:1] == ['1']:
                steps[-1].append(Placement.read(number, line, comments))
                comments = []
            elif words[:1] == ['0'] and words[1:2] in (['STEP'], ['ROTSTEP']):
                steps.append([])
            elif words:
                fixed |= words[0] != '0' or words[1:2] != [] and words[1].startswith(METAS)
                comments.append(line)
        steps = [step for step in steps if step]
        footer = [line for _, line in block[end:] if line.split()[1:2] not in (['STEP'], ['ROTSTEP'])]
        return Section(name, [line for _, line in block[:start]], steps, footer, fixed, before=sum(map(len, steps)))

    def text(self, source):
        """The file with new steps where they changed, and all other lines as they were in `source`."""
        kept, name = defaultdict(list), None
        for line in source.splitlines():
            if line.split()[:2] == ['0', 'FILE'] or name is None:
                name = normalized(line.split(None, 2)[2].strip()) if line.split()[:2] == ['0', 'FILE'] else ''
            kept[name].append(line)
        lines = []
        for name, section in self.sections.items():
            if name not in self.changed:
                lines += kept[name]
                continue
            lines += section.header
            for number, step in enumerate(section.steps):
                lines += [*(['0 STEP'] if number else []), *(line for thing in step for line in thing.lines())]
            lines += section.footer
        newline = '\r\n' if '\r\n' in source else '\n'
        return newline.join(lines) + newline

    def child(self, thing):
        """The submodel that a thing is a copy of, or None for a part."""
        section = self.sections.get(normalized(thing.reference))
        return section if isinstance(section, Section) else None

    def height(self, name):
        return 1 + max((self.height(normalized(thing.reference)) for thing in self.sections[name].things if self.child(thing)), default=0)

    def home(self, name):
        """(origin, matrix) of the first copy of a submodel."""
        todo, seen = [(self.root, (), np.eye(3))], set()
        while todo:
            at, origin, matrix = todo.pop()
            if at == name:
                return origin, matrix
            if at not in seen:
                seen.add(at)
                todo += [(normalized(thing.reference), origin + thing.origin, matrix @ thing.matrix)
                         for thing in reversed(self.sections[at].things) if self.child(thing)]
        return None

    def lift(self, name, things):
        """Move things out of a submodel, to where each copy of it is placed; (the models that hold them now)."""
        section, holders = self.sections[name], set()
        section.steps = [kept for step in section.steps if (kept := [thing for thing in step if thing not in things])]
        section.given += len(things)
        self.changed.add(name)
        for key, other in self.sections.items():
            if not isinstance(other, Section) or not any(self.child(thing) is section for thing in other.things):
                continue
            steps = []
            for step in other.steps:  # What moves up gets a step of its own, after the one it was in
                kept = [thing for thing in step if section.steps or self.child(thing) is not section]
                moved = [one.inside(thing) for thing in step if self.child(thing) is section for one in things]
                steps += [new for new in (kept, moved) if new]
            other.steps = steps
            holders.add(key)
        self.changed |= holders
        if not section.steps:
            del self.sections[name]
        return holders

    def extract(self, name, things):
        """Turn things of a submodel into a new submodel beside it, and place that instead."""
        section, stem = self.sections[name], PurePosixPath(self.sections[name].name.replace('\\', '/')).stem
        number = next(n for n in range(2, 10 ** 6) if f'{stem}-{n}.ldr'.casefold() not in self.sections)
        title, header = f'{stem}-{number}.ldr', []
        for k, line in enumerate(section.header):
            words = line.split()[:2]
            header.append(f'0 FILE {title}' if words == ['0', 'FILE'] else f'0 Name: {title}' if words == ['0', 'Name:']
                          else f'0 Piece {number} of {stem}' if k == 1 else line)
        self.sections[title.casefold()] = Section(title, header, [list(things)], ['0 NOFILE'], before=len(things))
        whole = Placement((), [f'0 // {stem}-{number}: a piece to build first'], '16', np.zeros(3), np.eye(3), title)
        places = [(k, step.index(thing)) for thing in things for k, step in enumerate(section.steps) if thing in step]
        at, index = max(places)
        section.steps[at].insert(index, whole)
        section.steps = [kept for step in section.steps if (kept := [thing for thing in step if thing not in things])]
        self.changed |= {name, title.casefold()}
        return whole, title.casefold()


class Bench:
    """One submodel on the table, in its first copy: what holds its things, what is in their way, and what comes off next."""

    def __init__(self, document, name, known, number):
        origin, matrix = document.home(name)
        self.known, self.document, self.section, self.whole = known, document, document.sections[name], name == document.root
        self.things = self.section.things
        self.inner = np.full(len(known.paths), -1)  # The thing of a submodel that a part is in, one level down
        self.inners = []
        self.parts = [self.leaves(thing, origin, number) for thing in self.things]
        self.label = np.full(len(known.paths), -1)
        for thing, parts in enumerate(self.parts):
            self.label[parts] = thing
        self.joint = neighbours(np.concatenate([(pairs := self.between(known.joined)), pairs[:, ::-1]]))
        self.ways = [self.between(pairs) for pairs in known.ways]
        reach = depths(known, matrix[:, 1])
        self.lowest = {thing: reach[parts].max() for thing, parts in enumerate(self.parts)}
        self.matrix = matrix
        self.number = {id(thing): k for k, thing in enumerate(self.things)}
        self.step = {id(thing): k for k, step in enumerate(self.section.steps) for thing in step}
        self.low = np.array([known.low[parts].min(axis=0) for parts in self.parts])
        self.high = np.array([known.high[parts].max(axis=0) for parts in self.parts])

    def leaves(self, thing, origin, number, inner=None):
        """The numbers of the parts in a thing."""
        path, section = origin + thing.origin, self.document.child(thing)
        if section is None:
            part = number[path]
            if inner is not None:
                self.inner[part] = inner
            return [part]
        parts = []
        for below in section.things:
            if inner is None:
                self.inners.append((section, below))
            parts += self.leaves(below, path, number, len(self.inners) - 1 if inner is None else inner)
        return parts

    def between(self, pairs):
        """Pairs of parts as pairs of different things of this submodel."""
        first, second = self.label[pairs[:, 0]], self.label[pairs[:, 1]]
        ours = (first >= 0) & (second >= 0) & (first != second)
        codes = np.unique(first[ours] * len(self.things) + second[ours])
        return np.stack(np.divmod(codes, max(len(self.things), 1)), axis=1)

    def slides(self, thing, others):
        return slides_out(self.parts[thing], [part for other in others for part in self.parts[other]], self.known.held, self.known.boxes)

    def faults(self, steps):
        """How many things are blocked, or in the whole model loose, when their step comes."""
        steps = [[self.number[id(thing)] for thing in step] for step in steps]
        blocked, loose = follow(steps, self.joint, [way for pairs in self.ways for way in both_ways(pairs)], self.lowest, self.slides)
        return len(blocked) + len(loose) * self.whole

    def works(self):
        """Whether the steps are fine as they are."""
        return max(map(len, self.section.steps)) <= STEP and not self.faults(self.section.steps)

    def unseen(self, things):
        """How many flat things the others hide, if all of these go in in one step."""
        rows = [self.number[id(thing)] for thing in things]
        return hidden(self.low[rows], self.high[rows], self.matrix[:, 1]).sum()

    def in_steps(self, batches, before=()):
        """Turn a building order, a list of batches that go in together, into steps.

        A step takes the next batch and those that go with it from further on: the same step of the agent, or copies of
        the same submodel. It may skip others if they still fit in afterwards, and it hides no flat part of its own.
        """
        ways = [way for pairs in self.ways for way in both_ways(pairs)]
        place = {self.number[id(thing)]: -1 for thing in before}
        place.update((self.number[id(thing)], k) for k, batch in enumerate(batches) for thing in batch if id(thing) in self.number)
        single = {}  # For what goes in alone: the ways in which nothing blocks it
        for batch in batches:
            if len(batch) == 1 and (thing := self.number.get(id(batch[0]))) is not None:
                single[id(batch[0])] = [way for way in ways if all(place.get(other, np.inf) > place[thing] for other in way.get(thing, ()))]
        kind = lambda batch: (self.document.child(batch[0]) and normalized(batch[0].reference)) or self.step.get(id(batch[0]))
        left, steps, done = list(batches), [], {self.number[id(thing)] for thing in before}
        while left:
            step, rest, skipped = list(left[0]), [], set()
            for k, batch in enumerate(left[1:AHEAD], 1):
                thing = self.number.get(id(batch[0]))
                fits = kind(batch) == kind(step) and len(step) + len(batch) <= STEP and (not skipped or len(batch) == 1 and thing is not None)
                if fits and skipped:
                    near = self.joint.get(thing, set())
                    fits = not near & skipped or near & (done | {self.number[id(one)] for one in step})
                    fits = fits and all(any(thing not in way.get(self.number[id(one)], ()) for way in single[id(one)]) for one, in rest)
                if fits and (self.document.child(batch[0]) or self.unseen(step + batch) <= self.unseen(step) + self.unseen(batch)):
                    for one, in rest:
                        single[id(one)] = [way for way in single[id(one)] if thing not in way.get(self.number[id(one)], ())]
                    step += batch
                elif len(step) < STEP and single.get(id(batch[0])) and len(batch) == 1:
                    rest.append(batch)
                    skipped.add(thing)
                else:
                    break
            else:
                k = min(len(left), AHEAD)
            left = rest + left[k:]
            steps += [step[k:k + STEP] for k in range(0, len(step), STEP)]
            done.update(self.number[id(thing)] for thing in step if id(thing) in self.number)
        return steps

    def in_sight(self):
        """The steps, with a new one wherever a flat part would hide another of its step, if the order allows that."""
        old = self.section.steps
        cuts = [self.in_steps([[thing] for thing in step], sum(old[:k], [])) if self.unseen(step) else [step] for k, step in enumerate(old)]
        if len(old) == sum(map(len, cuts)):
            return old
        limit = self.faults(old)
        if self.faults(new := [step for steps in cuts for step in steps]) <= limit:
            return new
        new = []
        for k, steps in enumerate(cuts):
            new += steps if len(steps) > 1 and self.faults([*new, *steps, *old[k + 1:]]) <= limit else [old[k]]
        return new

    def crowded(self):
        """`ways` where the bounding box of any part counts as in the way: worth avoiding, but no proof."""
        parts = np.flatnonzero(self.label >= 0)
        low, high = self.known.low[parts].copy(), self.known.high[parts].copy()
        square = np.isin(parts, self.known.boxes[0])
        body = np.isin(self.known.boxes[0], parts)  # Both in the order of the parts
        low[square], high[square] = self.known.boxes[1][body], self.known.boxes[2][body]
        reach = np.where(square, 1, STUD)
        slack = np.maximum(reach[:, None], reach[None, :])
        ways = []
        for axis, pairs in zip((1, 0, 2), self.ways):
            ahead = low[None, :, axis] >= high[:, None, axis] - slack
            for m in {0, 1, 2} - {axis}:
                ahead &= (low[:, None, m] < high[None, :, m] - slack) & (low[None, :, m] < high[:, None, m] - slack)
            first, second = np.nonzero(ahead)
            boxes = self.between(np.stack([parts[first], parts[second]], axis=1))
            ways.append(np.unique(np.concatenate([pairs, boxes]), axis=0))
        return ways

    def take_apart(self):
        """(what comes off, the last thing first; what does not). Each entry is a list of things that come off together."""
        count = len(self.things)
        plain = len(self.ways) * 2
        ways = [pairs[:, ::sign] for pairs in [*self.ways, *self.crowded()] for sign in (1, -1)]
        waits = np.stack([np.bincount(pairs[:, 0], minlength=count) for pairs in ways])  # On how many things, each way
        blocks = [(pairs[(order := np.argsort(pairs[:, 1], kind='stable')), 0], np.searchsorted(pairs[order, 1], np.arange(count + 1)))
                  for pairs in ways]
        easy = [*range(6, plain), *range(plain, len(ways))]  # Clear of bounding boxes too, or a way they say nothing about
        axis = int(np.abs(self.matrix[:, 1]).argmax())
        below = 2 * (1, 0, 2).index(axis) + (self.matrix[axis, 1] < 0)  # The way straight down
        upward = [way for way in range(len(ways)) if way not in (below, plain + below)]
        corner = (self.known.low + self.known.high) / 2 @ self.matrix  # In the frame of the submodel
        table = max(self.lowest.values()) - 1

        def key(thing):  # In one step the highest things first, area by area
            middle = corner[self.parts[thing]].mean(axis=0)
            return (round(self.lowest[thing] / PLATE),
                    -round(middle[2] / CELL), -round(middle[0] / CELL), -thing)

        keys = [key(thing) for thing in range(count)]
        present, heap, tier, waiting, order = set(range(count)), [], {}, set(), []

        def offer(thing):
            """The agent's last step first; in it what comes off upwards or sideways before what comes off below."""
            if waits[:plain, thing].all():
                return
            rank = bool(waits[easy, thing].all()), -self.step[id(self.things[thing])], bool(waits[upward, thing].all())
            if thing not in tier or rank < tier[thing]:
                tier[thing] = rank
                heapq.heappush(heap, (*rank, *keys[thing], thing))

        def remove(batch):
            order.append(batch)
            present.difference_update(batch)
            for thing in batch:
                touched = set()
                for way, (blocked, start) in enumerate(blocks):
                    freed = blocked[start[thing]:start[thing + 1]]
                    waits[way, freed] -= 1
                    touched.update(freed[waits[way, freed] == 0].tolist())
                for other in touched & present:
                    offer(other)
                for other in self.joint.get(thing, set()) & waiting:
                    waiting.discard(other)
                    if other in present:
                        heapq.heappush(heap, (*tier[other], *keys[other], other))

        def cut_off(thing):
            """What would hang in the air without this thing."""
            left, groups = self.joint.get(thing, set()) & present, []
            stands = lambda group: any(self.lowest[other] >= table for other in group)
            while left:
                todo = deque([left.pop()])
                group = {thing, *todo}
                while todo:  # The nearest first: what else this thing touches is close by
                    near = (self.joint[todo.popleft()] & present) - group
                    group |= near
                    left -= near
                    todo += near
                    if not left and not groups and self.lowest[thing] < table:
                        return set()  # One group holds all that this thing touches
                groups.append(group - {thing})
            hanging = sorted((group for group in groups if not stands(group)), key=len)
            if len(hanging) == len(groups) and sum(map(len, groups)) == len(present) - 1:
                hanging = hanging[:-1]  # The main piece may be held in the hand
            return set().union(*hanging)

        def together(hanging):
            """A thing with all that hangs on it, if they come off as one."""
            for lost, thing in hanging:
                group = lost | {thing}
                ours, others = np.isin(np.arange(count), list(group)), np.isin(np.arange(count), list(present - group))
                if others.any() and not all((ours[pairs[:, 0]] & others[pairs[:, 1]]).any() for pairs in ways[:plain]):
                    return self.outward(thing, group)
            return None

        def sideways():
            """A thing that comes off if it is lifted a little and then moved sideways."""
            stay = np.isin(np.arange(count), list(present))
            shut = np.ones(count, bool)
            for pairs in map(self.between, self.known.held[:3]):
                pairs = pairs[stay[pairs].all(axis=1)]
                for one in pairs.T:
                    shut &= np.isin(np.arange(count), one)
            able = sorted((thing for thing in present if not shut[thing]), key=keys.__getitem__)
            return next(([thing] for thing in able if not cut_off(thing) and self.slides(thing, present - {thing})), None)

        for thing in range(count):
            offer(thing)
        while present:
            if heap:
                thing = heapq.heappop(heap)[-1]
                if thing not in present or thing in waiting:
                    continue
                if len(present) > 1 and cut_off(thing):
                    waiting.add(thing)
                    continue
                remove([thing])
                continue
            hanging = sorted(((cut_off(thing), thing) for thing in waiting), key=lambda pair: (len(pair[0]), keys[pair[1]]))
            batch = len(present) > 1 and (together(hanging) or sideways()) or [thing for _, thing in hanging[:1]]
            if not batch:
                break
            waiting.difference_update(batch)
            remove(batch)
        return order, present

    def outward(self, thing, group):
        """A group in building order: the thing that holds it first."""
        order, seen = [thing], {thing}
        for one in order:
            near = sorted(self.joint.get(one, set()) & group - seen)
            seen.update(near)
            order += near
        return order

    def pieces(self):
        """The things one level down by the piece of their submodel that they are joined to; -1 for its largest piece."""
        count, (first, second) = len(self.inners), self.known.joined.T
        inside = (self.inner[first] >= 0) & (self.label[first] == self.label[second])
        graph = coo_matrix((np.ones(inside.sum()), (self.inner[first[inside]], self.inner[second[inside]])), shape=(count, count))
        piece, sizes, main = connected_components(graph, directed=False)[1], Counter(), {}
        for part in np.flatnonzero(self.inner >= 0):
            sizes[self.label[part], piece[self.inner[part]]] += 1
        for (thing, one), _ in sorted(sizes.items(), key=lambda item: item[1]):
            main[thing] = one
        return np.where(np.isin(piece, list(main.values())), -1, piece)

    def tangle(self, present, group_of):
        """The fewest groups of things that must move up out of their submodels for one more to come off: [(submodel, things)].

        `group_of` has the group of each thing one level down, or -1 if it has to stay. A group that is clamped, so that
        moving it up is not enough, counts double: at least one more would have to follow it.
        """
        fixed = np.array([section is None or section.fixed for section in map(self.document.child, self.things)])
        inner = np.where(self.inner >= 0, np.append(group_of, -1)[self.inner], -1)
        inner[(self.label >= 0) & fixed[self.label]] = -1
        among = lambda parts: np.isin(np.arange(len(self.inners) + 1), inner[parts])  # The last one is for -1
        stay = np.isin(self.label, list(present))
        ways = [pairs[stay[pairs].all(axis=1) & ((inner[pairs[:, 0]] != inner[pairs[:, 1]]) | (inner[pairs[:, 0]] < 0))][:, ::sign]
                for pairs in self.known.ways for sign in (1, -1)]
        shut = np.all([among(way[:, 0]) for way in ways], axis=0)  # Cannot come off, whichever way
        best, cost = (), np.inf
        for way in ways:
            within = self.label[way[:, 0]] == self.label[way[:, 1]]
            held = among(way[within, 1])  # Its own submodel cannot leave it behind, going this way
            way = way[~within]
            way = way[np.argsort(self.label[way[:, 0]], kind='stable')]
            for pairs in np.split(way, np.flatnonzero(np.diff(self.label[way[:, 0]])) + 1):
                left, cover, total = np.unique(inner[pairs], axis=0), [], 0
                clamped = {**{one: held[one] for one in left[:, 0]}, **{one: shut[one] for one in left[:, 1]}}
                while len(left) and total < cost and (left >= 0).any(axis=1).all():
                    tally = Counter(left[left >= 0].tolist())
                    cover.append(max(tally, key=lambda one: (tally[one], not clamped[one], -one)))
                    total += 1 + clamped[cover[-1]]
                    left = left[(left != cover[-1]).all(axis=1)]
                if cover and not len(left) and total < cost:
                    best, cost = cover, total
        chosen = [[self.inners[k] for k in np.flatnonzero(group_of == one)] for one in best]
        return [(group[0][0], [thing for _, thing in group]) for group in chosen]


def order_steps(text, known):
    """(text with steps that a person can follow, what changed). `known` holds the relations between the parts."""
    document = Document.read(text)
    number = {path: k for k, path in enumerate(known.paths)}
    sections = {name for name, section in document.sections.items() if isinstance(section, Section) and document.home(name)}
    names, moved, locked = set(sections), set(), set()
    todo = set(sections)

    def lift(section, things):
        moved.update(id(thing) for thing in things)
        name = normalized(section.name)
        todo.update({name}, document.lift(name, things))
        todo.intersection_update(document.sections)

    while todo:
        name = min(todo, key=lambda name: (document.height(name), name))
        todo.discard(name)
        section = document.sections[name]
        if section.fixed:
            continue
        bench = Bench(document, name, known, number)
        if bench.works():
            continue
        order, rest = bench.take_apart()
        tangle = rest and (bench.tangle(rest, bench.pieces()) or bench.tangle(rest, np.arange(len(bench.inners))))
        if tangle:
            for child, things in tangle:
                if not child.steps:  # Taken up whole by the turn before
                    continue
                if len(things) >= PIECE:  # A piece that is a submodel of its own
                    whole, new = document.extract(normalized(child.name), things)
                    todo.add(new)
                    things = [whole]
                lift(child, child.things if child.given + len(things) > TANGLED * child.before else things)
            todo.add(name)
            continue
        batches = [[bench.things[thing] for thing in batch] for batch in reversed(order)]
        if rest:  # Parts that no order puts together
            locked.update(part for thing in rest for part in bench.parts[thing])
            batches.insert(0, [bench.things[thing] for thing in sorted(rest)])
        for k, batch in enumerate(batches):
            if len(batch) > STEP and bench.whole and not (rest and k == 0):
                whole, new = document.extract(name, batch)
                todo.add(new)
                batches[k] = [whole]
        section.steps = bench.in_steps(batches)
        document.changed.add(name)
    for name, section in document.sections.items():
        if isinstance(section, Section) and not section.fixed and document.home(name):
            steps = Bench(document, name, known, number).in_sight()
            if steps is not section.steps:
                section.steps = steps
                document.changed.add(name)
    left = {name for name in document.sections if name in names or name in document.changed}
    return document.text(text) if document.changed else text, dict(moved=len(moved), new_submodels=sorted(document.sections[name].name for name in left - names),
                                     dissolved_submodels=sorted(names - left), locked=len(locked))


def same_parts(text, known, parts):
    """`known` for a file that must hold the same parts in the same places, or None if it does not."""
    from ldraw import parse_model_result
    from scipy.spatial import cKDTree
    from .document import physical_context
    model = parse_model_result(text, name='ordered.mpd').model
    found = list(physical_context(model, parts)[0].iter_occurrences(include_steps=True)) if model else []
    if len(found) != len(known.occurrences):
        return None

    def table(occurrences):
        groups = defaultdict(list)
        for k, one in enumerate(occurrences):
            groups[normalized(one.reference), str(one.colour)].append(
                (k, *(one.position.x, one.position.y, one.position.z), *(100 * v for row in one.matrix.rows for v in row)))
        return {key: np.array(rows, float) for key, rows in groups.items()}

    old, new, match = table(known.occurrences), table(found), {}
    if old.keys() != new.keys():
        return None
    for key, rows in old.items():
        gap, nearest = cKDTree(new[key][:, 1:]).query(rows[:, 1:])
        if gap.max() > 0.01 or len(set(nearest)) < len(rows):
            return None
        match.update(zip(rows[:, 0].astype(int).tolist(), new[key][nearest, 0].astype(int).tolist()))
    occurrences = [found[match[k]] for k in range(len(found))]
    return replace(known, occurrences=occurrences, paths=[tuple(item.source_line for item in one.path) for one in occurrences])


def make_followable(path, parts):
    """(text of the model with steps that a person can follow, report)."""
    text = path.read_bytes().decode('utf-8-sig')
    known = buildability.relations(path, parts)
    before = buildability.check_steps(text, known)
    ordered, changes = order_steps(text, known)
    same = same_parts(ordered, known, parts)
    if same is None:
        raise ValueError('The new steps would not hold the same parts in the same places')
    after = buildability.check_steps(ordered, same)
    count = lambda report: {name: len(value) if isinstance(value, list) else value for name, value in report.items()}
    if changes['locked']:
        keys = [buildability.key_part(group, known) for group in
                buildability.locked_groups(range(len(known.paths)), known.held, known.ways, known.boxes)]
        changes['remove_or_replace'] = [f'{same.occurrences[key].reference} (line {same.paths[key][-1]})' for key in keys]
    return ordered, dict(before=count(before), **count(after), **changes)
