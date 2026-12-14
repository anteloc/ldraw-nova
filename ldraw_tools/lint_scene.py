"""Per-run spatial index for rectangular lint trials on pyldraw3 1.7.0."""
from collections import defaultdict
from dataclasses import replace
from functools import cached_property
from importlib.metadata import version
from itertools import chain, product
from math import floor

import numpy as np
from ldraw import inspection

from .collision import collision_pairs
from .common import jsonable
from .connection_adapter import query_frames
from .technic import managed
from .geometry import components


def by_owner(contacts):
    result = defaultdict(list)
    for c in contacts:
        result[c.first_occurrence.index].append((c.first, c.second_occurrence, c.second, str(c.status)))
        result[c.second_occurrence.index].append((c.second, c.first_occurrence, c.first, str(c.status)))
    return result


def feature_cells(item):
    """Same feature reaches, cell width and inclusive endpoints as _candidate_occurrence_pairs."""
    cells = set()
    for feature in item.connections:
        box = inspection._feature_reach(item, feature, tolerance=0.25)
        spans = [range(floor(low / 20), floor(high / 20) + 1)
                 for low, high in zip(jsonable(box.min), jsonable(box.max))]
        cells.update(product(*spans))
    return cells


class LintSceneIndex:
    def __init__(self, baseline):
        self.scene = baseline.inspection
        self.library = baseline.library
        self.original_hits = {}
        self.section_groups = {}
        self.contacts = by_owner(baseline.contacts)
        self.groups = {idx: number for number, group in enumerate(baseline.components) for idx in group}
        self.frames = {o.index: o for o in baseline.frames.occurrences} if baseline.frames is not None else {}
        self.original = {o.index: o for o in self.scene.occurrences}
        # In this pinned matcher, winners and conflicts are resolved within each
        # occurrence pair. Keep the public full-scene path for other versions.
        self.pair_local = (baseline.frames is not None and version('pyldraw3') == '1.7.0'
                           and list(self.original) == sorted(self.original))

    @cached_property
    def claimants(self):
        claims = defaultdict(set)
        for i, rows in self.contacts.items():
            for own, peer, _, _ in rows:
                claims[i, own.feature_id].add(peer.index)
        return claims

    def supports_trial(self, changed, replacements):
        # Managed-to-managed fits have their own reach and ordering. Edges between
        # unchanged managed parts remain fixed even when another neighbourhood changes.
        if not self.pair_local:
            return False
        affected = chain(replacements.values(), (self.original[i] for i in changed))
        return not any(managed(f) for item in affected for f in item.connections)

    @cached_property
    def cells(self):
        result = defaultdict(list)
        for idx, item in self.frames.items():
            for cell in feature_cells(item):
                result[cell].append(idx)
        return result

    def incident_contacts(self, changed, replacements):
        """Overlay all copies together. Return all and only contacts incident on new parts."""
        local = replace(self.scene, occurrences=tuple(replacements.values()))
        new = {o.index: o for o in query_frames(local).occurrences}
        new_cells = defaultdict(list)
        pairs = set()
        for idx, item in new.items():
            for cell in feature_cells(item):
                for peer in self.cells.get(cell, ()):
                    if peer not in changed:
                        pairs.add(tuple(sorted((idx, peer))))
                for peer in new_cells[cell]:
                    pairs.add(tuple(sorted((idx, peer))))
                new_cells[cell].append(idx)

        contacts = []
        for a, b in sorted(pairs):
            contacts.extend(inspection._paired_contacts(
                new.get(a, self.frames[a]), new.get(b, self.frames[b]),
                tolerance=0.25, angular_tolerance=2.0))
        return sorted(contacts, key=lambda c: (c.first_occurrence.index, c.second_occurrence.index,
                                               c.first.feature_id or '', c.second.feature_id or ''))

    @cached_property
    def bounds(self):
        items = self.scene.occurrences
        return (np.array([jsonable(o.bounds.min) for o in items]),
                np.array([jsonable(o.bounds.max) for o in items]))

    def collisions(self, changed, replacements, regular):
        # Inclusive AABB intersection is a superset of the exact tolerance test.
        # Preserve source order for ties in the collision engine's stable X sweep.
        lo, hi = self.bounds
        nearby = set()
        for item in replacements.values():
            mask = ((lo <= jsonable(item.bounds.max)) & (hi >= jsonable(item.bounds.min))).all(axis=1)
            nearby.update(self.scene.occurrences[i].index for i in np.flatnonzero(mask))
        indices = sorted((nearby - changed) | replacements.keys())
        trial = replace(self.scene, occurrences=tuple(replacements.get(i, self.original[i]) for i in indices))
        yield from collision_pairs(trial, regular, moving=replacements if len(replacements) == 1 else None)

    def section_components(self, owner, step, paths, steps):
        """Components available inside this installed section by the candidate step."""
        key = owner, step
        if key not in self.section_groups:
            nodes = {i for i in self.original if paths[i][:-1] == owner and steps[i] <= step}
            # A hinge or another moving interface cannot establish that two pieces
            # belong to the same fixed assembly. One ordinary stud contact suffices.
            edges = ((i, peer.index) for i in nodes for own, peer, other, _ in self.contacts[i]
                     if peer.index in nodes and i < peer.index
                     and {str(own.kind), str(other.kind)} == {'stud', 'stud_receptacle'})
            self.section_groups[key] = {i: n for n, group in enumerate(components(nodes, edges)) for i in group}
        return self.section_groups[key]

    def original_hit(self, a, b, regular):
        key = tuple(sorted((a, b)))
        if key not in self.original_hits:
            pair = replace(self.scene, occurrences=tuple(self.original[i] for i in key))
            self.original_hits[key] = next(collision_pairs(pair, regular), None)
        return self.original_hits[key]
