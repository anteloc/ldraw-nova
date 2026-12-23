"""Plan-side constraints on a geometrically assessed merge."""
from collections import defaultdict

import numpy as np

from .builder import TECHNIC_KEYS, dependency_order
from .common import jsonable, normalized
from .identity import repeat_offsets
from .placement import clean, interfaces, select


class PlanDependencies:
    def __init__(self, plan):
        self.entries = {}
        self.readers = defaultdict(list)
        self.blocked = {}
        self.mirrored = False
        sections = dependency_order(plan['sections'])
        children = defaultdict(set)
        readers = []
        for si, section in enumerate(plan['sections']):
            name = normalized(section['name'])
            origin = getattr(plan, 'sources', {}).get(name, dict(pointer=f'/sections/{si}'))
            entries = self.entries[name] = {}
            if section.get('structure') or section.get('mechanism'):
                self.blocked[name] = 'declared_contract'
            for ti, step in enumerate(section['steps']):
                for pi, entry in enumerate(step):
                    entries[entry['id']] = entry
                    ref = normalized(entry.get('ref', ''))
                    children[name].add(ref)
                    if 'repeat' in entry and ref.endswith('.ldr'):
                        for ident, _ in repeat_offsets(entry):
                            entries[ident] = entry
                    self.mirrored |= 'mirror' in entry
                    if 'recolour' in entry:
                        self.blocked.setdefault(ref, 'recoloured_section')
                    if 'on' in entry or 'under' in entry:
                        mode = 'on' if 'on' in entry else 'under'
                        spec = entry[mode]
                        if isinstance(spec, dict) and spec.keys() & TECHNIC_KEYS:
                            self.blocked.setdefault(name, 'dependent_placement_context')
                        else:
                            where = dict(origin, section=section['name'], placement=entry['id'],
                                         pointer=f"{origin['pointer']}/steps/{ti}/{pi}")
                            readers.append((name, entry, mode, where))
                    elif not ('at' in entry or 'attach' in entry):
                        # Snap ranks the scene, flex routes can name deep paths, and joins insert parts.
                        self.blocked.setdefault(name, 'dependent_placement_context')
        if self.mirrored:
            return
        # An edit changes a definition wherever used, even in an uninstalled section.
        for section in reversed(sections):
            name = normalized(section['name'])
            if name in self.blocked:
                for child in children[name] & self.entries.keys():
                    self.blocked.setdefault(child, self.blocked[name])
        for owner, entry, mode, where in readers:
            spec = entry[mode]
            path = spec if isinstance(spec, str) else spec['to']
            names = path.split('/')
            for parent in names[:-1]:
                owner = normalized(self.entries[owner][parent]['ref'])
            self.readers[owner, names[-1]].append((entry, mode, where))

    def constraint(self, owner, locations):
        if self.mirrored:
            return 'mirrored_plan'
        if owner not in self.entries:
            return 'generated_or_imported_section'
        if owner in self.blocked:
            return self.blocked[owner]
        for loc in locations:
            if 'id' not in loc:
                return 'generated_placement'
            entry = self.entries[owner].get(loc['id'])
            if not entry or 'repeat' in entry:
                return 'derived_placement'
            loc['authored_colour'] = entry['colour']
        if any(loc['authored_colour'] != locations[0]['authored_colour'] for loc in locations[1:]):
            return 'different_palette_bindings'
        return None

    def source_review(self, locations, members, target, parts):
        """Describe only dependencies on the edited IDs. Module anchors are section-local constants."""
        owner = normalized(locations[0]['section'])
        requests = []
        retained = locations[0]['id']
        for loc, item in zip(locations, members, strict=True):
            name = loc['id']
            authored = self.entries[owner][name]
            if 'at' not in authored:
                mode = 'on' if 'on' in authored else 'under'
                requests.append(dict(role='member', file=loc['file'], pointer=loc['pointer'],
                                     placement=name, mode=mode, binding=authored[mode]))
            for entry, mode, where in self.readers[owner, name]:
                spec = entry[mode]
                path = spec if isinstance(spec, str) else spec['to']
                remapped = path.rpartition('/')[0]
                to = f'{remapped}/{retained}' if remapped else retained
                row = dict(where, role='dependent', mode=mode, binding=spec, proposed_to=to)
                old = item.occurrence.piece
                old_rot, new_rot = np.asarray(old.matrix.rows), np.asarray(target['matrix'])
                old_at, new_at = np.asarray(jsonable(old.position)), np.asarray(target['at'])
                if isinstance(spec, str):
                    dx, dz = entry.get('offset_studs', [0, 0])
                    shift = new_rot.T @ (old_at - new_at + old_rot @ [20*dx, 0, 20*dz])
                    row['proposed_offset_studs'] = clean(shift[[0, 2]] / 20)
                else:
                    if 'orient' not in entry and 'roll' not in spec and not entry['ref'].casefold().endswith('.ldr'):
                        row['check_roll'] = 'Rebuild and compare the orientation. Automatic roll depends on the supporting footprint.'
                    row.update(remap_site(parts, mode, spec, loc['ref'], old_rot, old_at, target, new_rot, new_at))
                requests.append(row)
        return requests


def remap_site(parts, mode, spec, old_ref, old_rot, old_at, target, new_rot, new_at):
    """Match the builder's face-relative selector by its position and outward axis in the owning section."""
    if mode == 'on':
        kind, face_key, index_key, default_face = 'studs', 'face', 'stud', '-Y'
    else:
        kind, face_key, index_key, default_face = 'sockets', 'socket_face', 'socket', '+Y'
    old_site = select(interfaces(parts, old_ref)[kind], spec.get(face_key, default_face),
                      spec.get(index_key, 0), kind, old_ref)
    position = old_at + old_rot @ old_site['at']
    axis = old_rot @ old_site['axis']
    indices = defaultdict(int)
    matches = []
    for site in interfaces(parts, target['ref'])[kind]:
        face = site['face']
        if (np.allclose(new_at + new_rot @ site['at'], position, rtol=0, atol=1e-4)
                and np.allclose(new_rot @ site['axis'], axis, rtol=0, atol=1e-4)):
            matches.append({face_key: face, index_key: indices[face]})
        indices[face] += 1
    return dict(site_in_section=clean(position), axis_in_section=clean(axis),
                proposed_selector=matches[0] if len(matches) == 1 else None)
