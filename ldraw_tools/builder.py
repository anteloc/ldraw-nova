"""Deterministic, schema-checked assembly plans using pyldraw3's writer."""
from __future__ import annotations

import json
import math
import copy
import hashlib
from pathlib import Path

import jsonschema
import numpy as np
from ldraw import Model, Piece, Vector, Matrix
from ldraw.lines import Comment

from .common import DATA, normalized, jsonable
from .geometry import profiles
from .validation import validate_text
from .identity import BuildError, Identity, Plan, repeat_offsets


def check_schema(plan):
    jsonschema.Draft202012Validator(json.loads((DATA / "plan.schema.json").read_text())).validate(plan)


def load_plan(path):
    """Resolve relative plan includes once; retain each module's authorship."""
    loaded, sections, assets = set(), [], []
    root_plan = None
    sources = {}

    def visit(path, active):
        nonlocal root_plan
        path = Path(path).resolve()
        if path in active:
            raise ValueError("Plan include cycle: " + " -> ".join(map(str, (*active,path))))
        if path in loaded:
            return
        if len(loaded) >= 200:
            raise ValueError("Plan exceeds 200 included files")
        loaded.add(path)
        raw = path.read_bytes()
        plan = json.loads(raw, parse_constant=lambda v: (_ for _ in ()).throw(ValueError(f"Nonfinite JSON {v}")))
        try:
            check_schema(plan)
        except jsonschema.ValidationError as exc:
            # Preserve the public exception type and the actual included source.
            exc.nova_file = str(path)
            raise
        if root_plan is None:
            root_plan = plan
        for section_index, section in enumerate(plan["sections"]):
            section = copy.deepcopy(section)
            section.setdefault("author",plan["author"])
            if plan.get("license"):
                section.setdefault("license",plan["license"])
            sources[normalized(section['name'])] = dict(file=str(path), pointer=f'/sections/{section_index}',
                                                       sha256=hashlib.sha256(raw).hexdigest())
            if isinstance(section.get('structure'), str):
                section['structure'] = str((path.parent / section['structure']).resolve())
            sections.append(section)
        for asset in plan.get("assets",[]):
            if isinstance(asset, str):
                asset = str((path.parent / asset).resolve())
            else:
                asset = copy.deepcopy(asset)
                asset['source'] = str((path.parent / asset['source']).resolve())
                if asset.get('checks', {}).get('obstacles'):
                    asset['checks']['obstacles'] = str((path.parent / asset['checks']['obstacles']).resolve())
            if asset not in assets:
                assets.append(asset)
        for child in plan.get("includes",[]):
            visit(path.parent / child, (*active,path))
    visit(path, ())
    # Licences were copied to the sections owned by each declaring plan. Keeping
    # the root licence here would incorrectly apply it to unlicensed includes.
    result = {k:v for k,v in root_plan.items() if k not in {"includes","assets","sections","license"}}
    result.update(sections=sections, assets=assets)
    check_schema(result)
    return Plan(result, sources=sources)


def frame(value):
    result = np.eye(4)
    result[:3, 3] = value["at"]
    result[:3, :3] = value.get("matrix", np.eye(3))
    a = result[:3, :3]
    if not np.isfinite(result).all() or not np.allclose(a.T @ a,np.eye(3),atol=1e-4,rtol=0) or np.linalg.det(a) < 0:
        raise ValueError("An anchor frame must use a finite proper rotation")
    return result


def select_plan(plan, section, *, colour=None):
    """Select the authored dependency closure before synthesis or geometry work."""
    from .document import parse_source, section_table
    table = {normalized(s['name']): s for s in plan['sections']}
    key = normalized(section)
    if key not in table:
        raise ValueError(f'Unknown plan section {section!r}')
    selected, wanted = [], set()

    def visit(name):
        if name in wanted:
            return
        wanted.add(name)
        if name in table:
            selected.append(copy.deepcopy(table[name]))
            for step in table[name]['steps']:
                for entry in step:
                    if 'ref' in entry:
                        visit(normalized(entry['ref']))
    visit(key)
    assets = []
    remaining = list(plan.get('assets', []))
    while remaining:
        added = []
        for asset in remaining:
            path = asset['source'] if isinstance(asset, dict) else asset
            if isinstance(asset, dict) and Path(path).suffix.lower() != '.mpd':
                names, references = {asset['namespace'] + '.ldr'}, set()
            else:
                models = section_table(parse_source(path))
                names = set(models)
                references = {normalized(p.reference) for m in models.values() for p in m.pieces}
            if wanted & names:
                assets.append(asset)
                wanted.update(references)
                added.append(asset)
        if not added:
            break
        remaining = [a for a in remaining if a not in added]
    if colour is not None:
        # A wrapper resolves inherited colours without changing the selected
        # section's local indices or structural hash.
        name = 'nova-plan-selection.ldr'
        if name in table:
            raise ValueError('Reserved scoped-review wrapper name is already used')
        selected.insert(0, dict(name=name, description='Selected plan section', steps=[[
            dict(id='selection', ref=table[key]['name'], colour=colour, at=[0, 0, 0])]]))
    result = Plan(copy.deepcopy(plan), sources=copy.deepcopy(getattr(plan, 'sources', {})))
    result.update(sections=selected, assets=assets)
    return result


def repeated(entries):
    for entry in entries:
        if "repeat" not in entry:
            yield entry
            continue
        for name, offset in repeat_offsets(entry):
            yield {**{k:v for k,v in entry.items() if k != "repeat"}, "id": name,
                   "at": (np.array(entry["at"]) + offset).tolist()}


def rotation(axis="y", degrees=0):
    """Active right-handed rotation on column vectors, in LDraw's coordinate frame."""
    if axis not in {"x", "y", "z"} or not math.isfinite(degrees):
        raise ValueError("Rotation needs axis x/y/z and finite degrees")
    a = math.radians(degrees)
    c, s = round(math.cos(a), 12), round(math.sin(a), 12)
    return Matrix({"x": [[1, 0, 0], [0, c, -s], [0, s, c]],
                   "y": [[c, 0, s], [0, 1, 0], [-s, 0, c]],
                   "z": [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[axis])


def serialize_mpd(model):
    """Always emit a main FILE block, UTF-8 without BOM, and specification CRLF."""
    text = model.to_ldraw()
    if not model.submodels:
        text = f"0 FILE {model.name}\n{text}\n0 NOFILE"
    return text.replace("\r\n", "\n").replace("\n", "\r\n") + "\r\n"


def dependency_order(sections):
    """Build referenced modules before using their physical snap interfaces."""
    table = {normalized(s['name']): s for s in sections}
    ordered, done, active = [], set(), set()
    def visit(key):
        if key in active:
            raise ValueError(f'Plan submodel cycle at {key}')
        if key in done:
            return
        active.add(key)
        for step in table[key]['steps']:
            for entry in step:
                child = normalized(entry.get('ref', ''))
                if child in table:
                    visit(child)
        active.remove(key)
        done.add(key)
        ordered.append(table[key])
    for key in table:
        visit(key)
    return ordered


def snap_placement(entry, model, models, placed, parts, matrix, instance_limit):
    from .connectivity import inspect_connections, snap_report
    from dataclasses import replace
    options = entry['snap']
    if options['to'] not in placed:
        raise ValueError('snap.to must identify an earlier placement in the same section')
    support, _ = placed[options['to']]
    moving = Piece.place(entry['ref'], colour=entry['colour'],
                         position=Vector(*options.get('near', jsonable(support.position))), matrix=matrix)
    preview = replace(model, objects=[*model.objects, moving],
                      submodels={normalized(m.name): m for m in models.values() if m is not model})
    inspection = inspect_connections(preview, parts, instance_limit)
    groups = [[o.index for o in inspection.occurrences if o.occurrence.path[0].piece is piece]
              for piece in (moving, support)]
    try:
        moving_index = groups[0][options.get('moving_leaf', 0)]
        fixed_index = groups[1][options.get('fixed_leaf', 0)]
    except IndexError as exc:
        raise ValueError('snap leaf index is outside the selected part/submodel') from exc
    candidate_index = options.get('candidate', 0)
    report = snap_report(preview, parts, moving_index, fixed_index, moving_depth=0,
                         limit=candidate_index+1, instance_limit=instance_limit,
                         moving_feature=options.get('moving_feature'), fixed_feature=options.get('fixed_feature'))
    if candidate_index >= len(report['candidates']):
        raise ValueError(f"snap {entry['id']}: no candidate {candidate_index}; inspect connector coverage/occupancy")
    candidate = report['candidates'][candidate_index]
    if candidate['collision']['status'] == 'blocked':
        raise ValueError(f"snap {entry['id']}: candidate collides with a rectangular body")
    local = candidate['local_placement']
    return Vector(*local['at']), Matrix(local['matrix'])


STUD_KEYS = {"face", "stud", "socket", "socket_face", "socket_at", "socket_axis"}
TECHNIC_KEYS = {"hole", "pin", "slide", "side", "next_to", "end", "past", "flip"}


def leaf_frame(target, model, placed, identity, mode):
    """(part code, (rotation, position)) of an earlier part named by ID or module/part path."""
    if "/" in target:
        leaf = identity.resolve(model.name, target)
        return leaf["ref"], (np.asarray(leaf["matrix"], float), np.asarray(leaf["at"], float))
    if target not in placed or placed[target][0] is None:
        raise ValueError(f"{mode} {target!r} must name an earlier placement in this section (or module/part path)")
    piece = placed[target][0]
    if not piece.reference.casefold().endswith(".dat"):
        raise ValueError(f"{mode} {target!r} is a section; name a part inside it, e.g. {target}/{identity.names(piece.reference)[0]}")
    return piece.reference, (np.asarray(piece.matrix.rows, float), np.asarray(jsonable(piece.position), float))


def join_placement(entry, model, placed, identity, parts, context, known):
    """Lay a part or module on an earlier part by matching holes; returns its pose and the pins."""
    from .placement import join, technic_ports
    options = entry["join"]
    support_code, frame = leaf_frame(options["to"], model, placed, identity, "join.to")
    ref = entry["ref"]
    my_port = None
    if normalized(ref) in known and not ref.casefold().endswith(".dat"):
        def my_port(name):
            path, _, port_id = name.rpartition("/")
            if not path:
                raise ValueError(f"{ref} is a section: name its hole as PART/hole, e.g. mount/{name}")
            leaf = identity.resolve(ref, path)
            ports = technic_ports(parts, leaf["ref"])
            if port_id not in ports:
                raise ValueError(f"{leaf['ref']} ({path}) has no port {port_id!r}; ports: {', '.join(ports)}")
            return leaf["ref"], ports[port_id], (np.asarray(leaf["matrix"], float), np.asarray(leaf["at"], float))
    rotation_matrix, position, pins, details = join(frame, support_code, options, parts, moving_code=ref, my_port=my_port)
    if context is not None:
        context.setdefault("seats", []).append(dict(section=model.name, placement=entry["id"], mode="join",
                                                    on=options["to"], **details))
    return Vector(*position), Matrix(rotation_matrix.tolist()), pins


def connector_placement(entry, model, placed, identity, parts, context):
    """Seat this part by a real interface of an earlier part.

    ``on`` puts a socket on a stud (or a Technic pin in a hole, or a hole on a
    pin); ``under`` pushes a stud into a socket of the part above.
    """
    from .placement import hang, mated, orient, seat, technic_seat
    mode = "under" if "under" in entry else "on"
    options = entry[mode]
    if "offset_studs" in entry:
        raise ValueError(f"{mode}: {{to, ...}} picks studs by face and index; offset_studs belongs to the on: ID form")
    if mode == "on" and options.keys() & TECHNIC_KEYS and options.keys() & STUD_KEYS:
        raise ValueError("A seat uses either Technic ports (hole, pin, slide) or studs (face, stud, socket), not both")
    target = options["to"]
    if "/" in target:
        leaf = identity.resolve(model.name, target)
        support_code, frame = leaf["ref"], (np.asarray(leaf["matrix"], float), np.asarray(leaf["at"], float))
    else:
        if target not in placed or placed[target][0] is None:
            raise ValueError(f"{mode}.to {target!r} must name an earlier placement in this section (or module/part path)")
        piece, support_code = placed[target]
        support_code = piece.reference
        frame = (np.asarray(piece.matrix.rows, float), np.asarray(jsonable(piece.position), float))
    if not support_code.casefold().endswith(".dat"):
        raise ValueError(f"{mode}.to {target!r} is a section; name a part inside it, e.g. {target}/{identity.names(support_code)[0]}")
    fixed = orient(entry["orient"]["up"], entry["orient"].get("x")) if "orient" in entry else None
    if mode == "under":
        rotation_matrix, position, details = hang(frame, support_code, entry["ref"], options, parts, orientation=fixed)
        count = mated(frame, support_code, (rotation_matrix, position), entry["ref"], parts, hanging=True)
        record = dict(socket=details["socket_at"], socket_face=details["socket"]["face"], mated=count)
    elif options.keys() & TECHNIC_KEYS:
        rotation_matrix, position, details = technic_seat(
            frame, support_code, entry["ref"], options, parts, orientation=fixed,
            resolve=lambda name: leaf_frame(name, model, placed, identity, "on.next_to"))
        record = dict(hole=details["hole"], pin=details["pin"], at=details["at"], behavior=details["behavior"])
    else:
        rotation_matrix, position, details = seat(frame, support_code, entry["ref"], options, parts, orientation=fixed)
        count = mated(frame, support_code, (rotation_matrix, position), entry["ref"], parts)
        record = dict(stud=details["stud_at"], stud_face=details["stud"]["face"], facing=details["facing"], mated=count)
    if context is not None:
        context.setdefault("seats", []).append(dict(section=model.name, placement=entry["id"], mode=mode, on=target,
                                                    **record))
    return Vector(*position), Matrix(rotation_matrix.tolist())


def changed_section(entry, models, copies, pending, identity, anchors, parts):
    """The name of a copy of the entry's section with its ``recolour`` and ``mirror`` applied."""
    from .mirror import mirror_section
    from .section_copies import recolour_section
    ref = entry["ref"]
    section = next((m for m in models.values() if normalized(m.name) == normalized(ref)), None)
    if section is None or ref.casefold().endswith(".dat"):
        raise ValueError(f"{'mirror' if 'mirror' in entry else 'recolour'} applies to a section placement; {ref} is a single part")
    if "recolour" in entry:
        section = recolour_section(section, {int(old): new for old, new in entry["recolour"].items()}, models, copies, parts)
        anchors[normalized(section.name)] = anchors.get(normalized(ref), {})
    if "mirror" in entry:
        section = mirror_section(section, entry["mirror"], models, copies, parts)
    for name, original in copies.items():
        route = next((flex["id"] for model, flex, _ in pending if model is original), None)
        if route:
            raise ValueError(f"{original.name} holds the generated route {route!r}, which a copy would lose: "
                             "place the hose or chain outside the module")
        identity.copied(original.name, models[name])
    return section.name


def attach_sections(root, models, authored):
    """Give the root its sections: all the plan's own, but of an asset only what the model uses."""
    from .document import dependency_closure
    root.submodels = {normalized(m.name): m for m in models.values() if m is not root}
    used = authored | {normalized(m.name) for m in dependency_closure(root)}
    root.submodels = {key: m for key, m in root.submodels.items() if key in used}


def build_plan(plan, parts, *, instance_limit=100000, asset_reports=None, context=None):
    check_schema(plan)
    from .catalog import resolve_plan
    plan = resolve_plan(plan, parts)
    if plan.get("includes"):
        raise ValueError("Resolve includes with load_plan(path) before build_plan")
    identity = Identity(plan)
    if context is not None:
        context["identity"] = identity
    names = [s["name"] for s in plan["sections"]]
    if len(set(map(normalized, names))) != len(names):
        raise ValueError("Section names must be unique ignoring case")
    models = {s["name"]: Model(name=s["name"]) for s in plan["sections"]}
    from .document import parse_source, section_table
    for asset in plan.get("assets", []):
        if isinstance(asset, dict):
            from .flex_workflow import prepare_asset
            report = prepare_asset(asset, parts)
            if asset_reports is not None:
                asset_reports.append(report)
            asset = report['output']
        for sub in section_table(parse_source(asset)).values():
            if normalized(sub.name) in {normalized(n) for n in models}:
                raise ValueError(f"Duplicate section {sub.name}; extract assets with unique namespaces")
            from dataclasses import replace
            models[sub.name] = replace(sub, submodels={})
            identity.imported[normalized(sub.name)] = sub.pieces
    known = set(map(normalized, models))
    anchors = {normalized(s["name"]): {name:frame(value) for name,value in s.get("anchors",{}).items()} for s in plan["sections"]}
    regular = profiles()
    pending = []
    copies = {}
    for section in dependency_order(plan["sections"]):
        model = models[section["name"]]
        model.set_header(description=section["description"], name=model.name, author=section.get("author",plan["author"]), ldraw_org="Model")
        if section.get("license",plan.get("license")):
            model.set_header(license=section.get("license",plan.get("license")))
        placed = {}
        for step_index, step in enumerate(section["steps"]):
            if step_index:
                model.add_step()
            for entry in repeated(step):
                try:
                    if len(placed) >= instance_limit:
                        raise ValueError(f"More than {instance_limit} direct placements in a section")
                    if entry["id"] in placed:
                        raise ValueError(f"Duplicate placement id {entry['id']} in {model.name}")
                    if 'flex' in entry:
                        if entry['colour'] not in parts.colours_by_code or entry['colour'] in (16, 24):
                            raise ValueError('Inline flex requires an explicit surface colour')
                        marker = Comment(f"// {entry['id']}: generated flexible route")
                        model.add(marker)
                        pending.append((model, entry, marker))
                        placed[entry['id']] = (None, None)
                        identity.add(model.name, entry, None)
                        continue
                    target = (entry.get('on') or entry.get('under') or entry.get('snap', {}).get('to')
                              or entry.get('attach', {}).get('to') or entry.get('join', {}).get('to'))
                    if isinstance(target, dict):
                        target = target['to'].split('/')[0]
                    if target in placed and placed[target][0] is None:
                        raise ValueError('Rigid placements cannot depend on generated flex geometry')
                    ref = entry["ref"]
                    code = ref.casefold().removesuffix(".dat")
                    if normalized(ref) not in known and parts.find_part(code=code) is None:
                        raise ValueError(f"Unknown reference {ref}; search/inspect the library first")
                    if entry["colour"] not in parts.colours_by_code or entry["colour"] == 24:
                        raise ValueError(f"Unknown or unsuitable placement colour {entry['colour']}")
                    if entry.keys() & {"recolour", "mirror"}:
                        ref = changed_section(entry, models, copies, pending, identity, anchors, parts)
                        known.update(map(normalized, copies))
                        entry = dict(entry, ref=ref)
                    if "orient" in entry:
                        from .placement import orient
                        matrix = Matrix(orient(entry["orient"]["up"], entry["orient"].get("x")).tolist())
                    else:
                        matrix = Matrix(entry["matrix"]) if "matrix" in entry else rotation("y", entry.get("yaw", 0))
                    pins = []
                    if "snap" in entry:
                        position, matrix = snap_placement(entry, model, models, placed, parts, matrix, instance_limit)
                    elif "join" in entry:
                        position, matrix, pins = join_placement(entry, model, placed, identity, parts, context, known)
                    elif isinstance(entry.get("on"), dict) or "under" in entry:
                        position, matrix = connector_placement(entry, model, placed, identity, parts, context)
                    elif "on" in entry:
                        support_id = entry["on"]
                        if support_id not in placed:
                            raise ValueError(f"on: {support_id} must refer to an earlier placement in the same section")
                        support, support_code = placed[support_id]
                        if (code not in regular or support_code not in regular
                                or not regular[code]['studs'] or not regular[support_code]['studs']):
                            raise ValueError("on placement only supports curated rectangular studded bricks/plates; use part inspection and explicit at for other parts")
                        if not np.allclose(np.array(support.matrix.rows)[:, 1], [0, 1, 0], atol=1e-6) or not np.allclose(np.array(matrix.rows)[:, 1], [0, 1, 0], atol=1e-6):
                            raise ValueError("on requires upright parts")
                        offset = entry.get("offset_studs", [0, 0])
                        delta = support.matrix * Vector(offset[0] * 20, -regular[code]["height"], offset[1] * 20)
                        position = support.position + delta
                        def stud_centres(profile, pose, orient):
                            return [pose + orient * Vector(20 * (x - (profile["x_studs"]-1)/2), 0, 20 * (z - (profile["z_studs"]-1)/2))
                                    for x in range(profile["x_studs"]) for z in range(profile["z_studs"])]
                        lower = stud_centres(regular[support_code], support.position, support.matrix)
                        upper = stud_centres(regular[code], position, matrix)
                        if not any(abs(a.x-b.x) < 1e-5 and abs(a.z-b.z) < 1e-5 for a in lower for b in upper):
                            raise ValueError(f"on: {entry['id']} has no aligned stud/socket with {support_id}; check half-stud offsets and part axes")
                    elif "attach" in entry:
                        attach = entry["attach"]
                        if attach["to"] not in placed:
                            raise ValueError("attach.to must identify an earlier placement in the same section")
                        support, _ = placed[attach["to"]]
                        try:
                            fixed_frame = anchors[normalized(support.reference)][attach["anchor"]]
                            moving_frame = anchors[normalized(ref)][attach["using"]]
                        except KeyError as exc:
                            raise ValueError(f"Unknown module anchor {exc.args[0]}; declare both interfaces in the plans") from exc
                        support_frame = frame(dict(at=[support.position.x,support.position.y,support.position.z],matrix=support.matrix.rows))
                        offset = frame(dict(at=attach.get("offset",[0,0,0])))
                        transform = support_frame @ fixed_frame @ offset @ np.linalg.inv(moving_frame)
                        position = Vector(*transform[:3,3])
                        matrix = Matrix(transform[:3,:3].tolist())
                    else:
                        position = Vector(*entry["at"])
                    model.add(Comment(f"// {entry['id']}: {entry.get('purpose', ref)}"))
                    piece = Piece.place(ref, colour=entry["colour"], position=position, matrix=matrix)
                    model.add(piece)
                    placed[entry["id"]] = (piece, code)
                    identity.add(model.name, entry, piece)
                    for number, pin in enumerate(pins):
                        name = f"{entry['id']}-pin-{number}"
                        if name in placed:
                            raise ValueError(f"Duplicate placement id {name} in {model.name}")
                        model.add(Comment(f"// {name}: {pin['ref']}"))
                        pin_piece = Piece.place(pin["ref"], colour=pin["colour"], position=Vector(*pin["position"]),
                                                matrix=Matrix(np.asarray(pin["matrix"]).tolist()))
                        model.add(pin_piece)
                        placed[name] = (pin_piece, pin["ref"].casefold().removesuffix(".dat"))
                        identity.add(model.name, dict(id=name), pin_piece)
                except BuildError:
                    raise
                except ValueError as exc:
                    raise BuildError(str(exc), **identity.where(model.name, entry['id'])) from exc
    root = models[names[0]]
    # MPD namespace is shared across all sections; serializer emits each section once.
    authored = set(map(normalized, names))
    attach_sections(root, models, authored)
    if pending:
        # All rigid transforms use the existing builder. Flex leaves are filled
        # only after the rigid source is valid, retaining their original STEP.
        rigid_model, rigid_diagnostics = validate_text(serialize_mpd(root), parts, name=names[0], instance_limit=instance_limit)
        if any(d['severity'] == 'error' for d in rigid_diagnostics):
            if rigid_model is not None:
                from .identity import annotate
                rigid_diagnostics = annotate(rigid_diagnostics, identity.map(rigid_model, parts, instance_limit=instance_limit))
            raise BuildError('Rigid source checks failed before synthesis', stage='rigid', diagnostics=rigid_diagnostics)
        from .flex_plan import prepare_inline
        curves = {}
        for model, entry, marker in pending:
            try:
                report, measured = prepare_inline(model.name, entry, identity, parts, author=plan['author'])
                for sub in section_table(parse_source(report['output'])).values():
                    if normalized(sub.name) in {normalized(n) for n in models}:
                        raise ValueError(f'Duplicate generated section {sub.name}')
                    from dataclasses import replace
                    models[sub.name] = replace(sub, submodels={})
                piece = Piece.place(report['root'], colour=entry['colour'])
                offset = model.objects.index(marker)
                model.objects.insert(offset + 1, piece)
                identity.add(model.name, entry, piece)
                curves[normalized(model.name), entry['id']] = (measured, entry['flex'].get('checks', {}))
                if asset_reports is not None:
                    asset_reports.append(report)
            except BuildError as exc:
                raise BuildError(str(exc), stage=exc.stage, diagnostics=exc.diagnostics,
                                 **identity.where(model.name, entry['id'])) from exc
            except (ValueError, OSError) as exc:
                raise BuildError(str(exc), stage='flex', **identity.where(model.name, entry['id'])) from exc
        if context is not None:
            context['curves'] = curves
        attach_sections(root, models, authored)
    text = serialize_mpd(root)
    parsed, diagnostics = validate_text(text, parts, name=names[0], instance_limit=instance_limit)
    return text, parsed, diagnostics
