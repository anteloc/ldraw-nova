"""Feature neighbourhoods for the pinned pyldraw3 1.7.0 contact matcher."""
from collections import defaultdict
from dataclasses import replace
from functools import cached_property
from itertools import chain, combinations, product
from math import floor

import numpy as np
from ldraw import inspection

from .common import jsonable


def feature_cells(item):
    """Same feature reaches, cell width and inclusive endpoints as _candidate_occurrence_pairs."""
    spans = set()
    for feature in item.connections:
        box = inspection._feature_reach(item, feature, tolerance=0.25)
        spans.add(tuple(range(floor(low / 20), floor(high / 20) + 1)
                        for low, high in zip(jsonable(box.min), jsonable(box.max))))
    return {cell for extent in spans for cell in product(*extent)}


class StudEntryFilter:
    """Prune studs outside the pinned matcher's entry slab before its exact pair query."""

    def __init__(self, item):
        self.item = item
        matrix = np.asarray(item.occurrence.matrix.rows)
        self.axes = None
        bounds = item.local.bounds
        absolute = np.abs(matrix)
        if (bounds is not None and np.isin(matrix, [-1, 0, 1]).all()
                and (absolute.sum(axis=0) == 1).all() and (absolute.sum(axis=1) == 1).all()):
            # Local coordinates use signed permutations of (stud position - part origin).
            self.axes = np.abs(matrix).argmax(axis=0)
            self.signs = matrix[self.axes, np.arange(3)]
            self.origin = np.array(jsonable(item.occurrence.position))
            self.low, self.high = np.array(jsonable(bounds.min)), np.array(jsonable(bounds.max))
        studs = [f for f in item.connections if f.kind is inspection.ConnectionKind.STUD]
        self.points = None
        if len(studs) >= 8:
            self.studs = studs
            self.points = np.array([jsonable(f.position) for f in studs])
            self.other = tuple(f for f in item.connections if f.kind is not inspection.ConnectionKind.STUD)

    def facing(self, peer):
        if self.points is None or peer.axes is None:
            return self.item
        points = (self.points - peer.origin)[:, peer.axes] * peer.signs
        # The native entry test requires lateral coordinates inside bounds +/- tolerance,
        # and the dominant-axis entry distance <= tolerance. Its normalized axis component
        # is at most one. Leave a margin at the face for floating-point ties.
        tol = 0.250000001
        inside = ((points >= peer.low - tol) & (points <= peer.high + tol)).all(axis=1)
        surface = ((np.abs(points - peer.low) <= tol) | (np.abs(points - peer.high) <= tol)).any(axis=1)
        keep = np.flatnonzero(inside & surface)
        if len(keep) == len(self.studs):
            return self.item
        # The matcher handles studs separately from other kinds; preserve each list's order.
        return replace(self.item, connections=self.other + tuple(self.studs[i] for i in keep))


def paired_contacts(a, b):
    first, second = a.facing(b), b.facing(a)
    for contact in inspection._paired_contacts(first, second, tolerance=0.25, angular_tolerance=2.0):
        yield replace(contact, first_occurrence=a.item, second_occurrence=b.item)


def contact_order(c):
    return c.first_occurrence.index, c.second_occurrence.index, c.first.feature_id or '', c.second.feature_id or ''


def recessed_seats(items, known, *, only=None):
    """Contacts where a stud stands exactly in a socket that the matcher rejected.

    pyldraw 1.7 accepts a stud only at the face of the other part's bounding box.
    A bracket's flange, a clip or a curved slope's lip reaches past the sockets, so
    correctly seated parts looked loose (201 of 4,729 stud joints in eight official
    sets). A stud and an opposed socket at the same point need no such test.
    ``only`` limits the result to contacts that touch these occurrences.
    """
    kinds = inspection.ConnectionKind
    taken = {(o.index, f.feature_id, peer.index) for c in known
             for o, f, peer in ((c.first_occurrence, c.first, c.second_occurrence),
                                (c.second_occurrence, c.second, c.first_occurrence)) if f.kind is kinds.STUD}
    studs = defaultdict(list)
    for item in items:
        for feature in item.connections:
            if feature.kind is kinds.STUD:
                studs[tuple(map(round, jsonable(feature.position)))].append((item, feature))
    for item in items:
        for socket in item.connections:
            if socket.kind is not kinds.STUD_RECEPTACLE:
                continue
            point = jsonable(socket.position)
            cells = product(*({round(v - 0.25), round(v + 0.25)} for v in point))
            for owner, stud in chain.from_iterable(studs.get(cell, ()) for cell in cells):
                key = owner.index, stud.feature_id, item.index
                if (owner.index == item.index or key in taken or stud.axis.dot(socket.axis) > -0.9994
                        or (only is not None and owner.index not in only and item.index not in only)
                        or max(abs(a - b) for a, b in zip(jsonable(stud.position), point)) > 0.25):
                    continue
                taken.add(key)
                first, second = ((owner, stud), (item, socket)) if owner.index < item.index else ((item, socket), (owner, stud))
                yield inspection.ConnectionContact(
                    first_occurrence=first[0], second_occurrence=second[0], first=first[1], second=second[1],
                    residual=inspection.connection_residual(first[1], second[1]),
                    status=inspection._contact_status(first[1], second[1]))


class FrameIndex:
    """Shared baseline broad phase for a supplemental match and all subsequent trials."""

    def __init__(self, frames):
        self.items = {o.index: o for o in frames.occurrences} if frames is not None else {}

    @cached_property
    def cells(self):
        result = defaultdict(list)
        for idx, item in self.items.items():
            for cell in feature_cells(item):
                result[cell].append(idx)
        return result

    @cached_property
    def filters(self):
        return {i: StudEntryFilter(item) for i, item in self.items.items()}

    def contacts(self):
        pairs = {pair for members in self.cells.values() for pair in combinations(members, 2)}
        filters = self.filters
        return sorted((c for a, b in sorted(pairs) for c in paired_contacts(filters[a], filters[b])), key=contact_order)
