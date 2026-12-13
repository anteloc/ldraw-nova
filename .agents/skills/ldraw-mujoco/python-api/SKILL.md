---
name: python-api
description: 'The Python API behind the CLI: `import_ldraw(path, library=..., shadows=[...], sections=[...])` and its result (`model`, `spec`, `report`, `connections`), `ldraw_mujoco.simulation.hold(model, seconds, tolerance, settle)`, `check`, `interference` and `support` functions returning the CLI''s reports, editing `result.spec` and recompiling, `spec.to_xml()`, and the import report fields (`bodies`, `links`, `connections`, `unlinked_parts`, `occurrences`, `instances`, `connection_metadata`). Use when scripting checks over several models, looking up a part''s connector features, or inspecting why parts attach in Python instead of the CLI.'
---

# Python API

Run the same checks from Python, script them over several models, or look into
how parts attach. The CLI is a thin layer over these functions; run your
scripts in ldraw-mujoco's environment, which ldraw-nova installs at
`bin/uv-tools/ldraw-mujoco/bin/python` (`bin/uv-tools/ldraw-mujoco/bin/python SCRIPT.py`
from the repository root).

## Check functions

```python
from ldraw_mujoco import check, interference, support

report = check("output/TASK/ai-NAME.mpd", library="data/ldraw", shadows=["data/offLibShadow"])
print(report["passed"], report["failed_stage"], report["fixes"][:3])
```

`check(path, library=..., shadows=[...])` returns the same report the
`check` command writes to `check.json`. `interference(path, library=...)` and
`support(path, library=..., shadows=[...])` return their stage's report. All of
them, and `import_ldraw`, take `sections=[...]` (see
[select-sections](../select-sections/SKILL.md)). Pass the libraries
explicitly: there is no default library or shadow, and `shadows=[]` checks
without external connector metadata, so far fewer parts attach.

All arguments after the path are keywords. `check` also takes `tolerance`,
`seconds`, `solver`, `all_stages` (the CLI's `--all`) and `output_dir`, which
receives `check.json` and, once physics ran, the scene; `interference` takes
`tolerance`. The package also exports `inspect_ldraw(path)`, the `inspect`
inventory.

## Import and hold

```python
from ldraw_mujoco import import_ldraw
from ldraw_mujoco.simulation import hold

result = import_ldraw("data/models-annotated/106-1.mpd")
data, report = hold(result.model, seconds=5)
moved = [body["name"] for body in report["moved_bodies"]]
print("holds" if report["holds"] else f"crumbles: {moved}")
```

This example relies on `LDRAW_DIR` and `LDCAD_SHADOW_LIB`; pass `library=...`
and `shadows=[...]` otherwise.

`import_ldraw` resolves geometry and library connectors, attaches the parts
whose connectors mate, builds an editable `MjSpec` and compiles it once in
memory. The result holds:

| Attribute | Contents |
|---|---|
| `result.model` | the compiled MuJoCo model |
| `result.spec` | the editable `MjSpec`; call `result.spec.compile()` for a new model and create matching `MjData` |
| `result.report` | the import report (below) |
| `result.connections` | pyldraw3 `ConnectionFeature` tuples per normalized part reference |

`hold(model, seconds=5, tolerance=0.002, settle=0.2)` steps the physics once,
headless, and stops at the first body that moves beyond `tolerance` (meters).
The first `settle` seconds are reported (`settle_displacement_m`,
`settle_body`) but not judged; `settle=0` is the strict check `check` uses. For
your own loop, call `mujoco.mj_step(model, data)` directly. Use
`result.spec.to_xml()` for a portable scene.

## Import report

| Key | Contents |
|---|---|
| `bodies` | each body with `parent`, `joint` (`free`, `rigid`, `hinge`, `ball`) and owning `instance_id` |
| `links` | each attachment's bodies, kind, anchor and axis in meters, contact count, part IDs; `constraint` is `tree` or `loop` |
| `connections` | contact counts by status and connector kind, and `unlinked_parts`, the parts without a confirmed mate |
| `occurrences` | part IDs, `reference`, `matrix_ldraw`, `position_ldu`, geom names |
| `instances` | included model/submodel/part nodes and their bodies (`null` for containers) |
| `selected_instances` | the resolved selection IDs |
| `connection_metadata` | per reference, connector `coverage` and diagnostics |
| `excluded_hull_overlaps` | connected pairs whose hulls overlap more than 0.2 mm and do not collide |
| `scene_offset_m`, `coordinate_mapping` | how LDraw positions map into the scene |
| `nmesh`, `nbody`, `nq`, `nv` | compiled sizes |

`check` writes this report as `import.json` and the scene as `scene.xml` once
hold has run.

## Look up a part's connectors

```python
tyre = next(o for o in result.report["occurrences"] if o["id"] == "0/46/1")
ref = tyre["reference"].replace("\\", "/").casefold()
features = result.connections[ref]  # Tuple of pyldraw3 ConnectionFeature objects
coverage = result.report["connection_metadata"][ref]["coverage"]
```

Positions and profile dimensions are in part-local LDU. Each feature carries its
frame, kind, role and available provenance. The occurrence's `matrix_ldraw` and
`position_ldu` place it in the source assembly; apply the coordinate mapping
(`(x, z, -y)`, 1 LDU = 0.0004 m) and `scene_offset_m` to locate it in the
initial MuJoCo scene. A library part can have an empty tuple. Embedded and other
document-local DATs have `not_queried` coverage and no dictionary entry, so
they never attach.

## Experiment with physics

The physics settings are constants in `importer.py`: timestep 1 ms, gravity
−9.81 m/s², density 1050 kg/m³, sliding friction 0.6, joint friction 0.01 N·m.
To experiment, edit MuJoCo's own objects and recompile: the spec
(`spec.option.timestep`, `spec.find_default("collision").geom.friction`) or the
compiled model (`model.geom_friction`, `model.dof_frictionloss`). Pass
`solver="cg"` to `import_ldraw` for thousands of touching parts.

## Source docs

Verbatim copies, for details not covered above:

- [README.md](references/README.md)
