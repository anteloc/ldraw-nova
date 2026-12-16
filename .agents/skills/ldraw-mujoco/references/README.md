# LDraw in MuJoCo

Check LDraw models (`.mpd`, `.ldr`, `.dat`) for parts that interpenetrate,
sit off their studs, float or fall, and get the source lines to fix (see
[Check a model stage by stage](#check-a-model-stage-by-stage)). Underneath, one
pyldraw3 → `MjSpec` builder imports every physical part as its own body,
attached where their LDraw connectors mate: studs hold rigidly, pins, clips and
hinges turn.

## Quick start

Requires Python 3.12+, [uv](https://docs.astral.sh/uv/), an LDraw parts
library and an LDCad shadow library, the connector metadata that decides which
parts attach. Neither has a default: pass `--library` and `--shadow` (Python:
`library=...`, `shadows=[...]`), or set `LDRAW_DIR` and `LDCAD_SHADOW_LIB`. The
parts library must contain `parts/`, `p/` and `LDConfig.ldr`. Its index is
generated without modifying the library, in your cache folder
(`~/Library/Caches/ldraw-mujoco` on macOS, `~/.cache/ldraw-mujoco` on Linux)
unless Python callers pass `cache=`. No downloads occur.

In ldraw-nova, `./setup.sh` installs the pinned release as `bin/ldraw-mujoco` (an isolated environment
under `bin/uv-tools/`), the parts library in `data/ldraw` and the shadow library in `data/offLibShadow`.
Run the commands below from the repository root; run Python scripts with
`bin/uv-tools/ldraw-mujoco/bin/python`. Cloning the tool and `uv sync --locked` is only for developing it.

```sh
export LDRAW_DIR=data/ldraw LDCAD_SHADOW_LIB=data/offLibShadow  # The examples below assume these.
```

In Python, import the complete model, check once that it holds still, then look
at the result. The importer resolves geometry and library connectors, attaches
the parts whose connectors mate, builds an editable `MjSpec`, and compiles it
once in memory.

```python
from ldraw_mujoco import import_ldraw
from ldraw_mujoco.simulation import hold

result = import_ldraw("data/models-annotated/106-1.mpd")
data, report = hold(result.model, seconds=5)
moved = [body["name"] for body in report["moved_bodies"]]
print("holds" if report["holds"] else f"crumbles: {moved}")
```

`hold` steps the physics once, headless and as fast as possible, and stops as
soon as the verdict is known.

For your own headless loop, call `mujoco.mj_step(model, data)` directly. After
editing `result.spec`, call `result.spec.compile()` to obtain a new model and
create matching `MjData`. Use `result.spec.to_xml()` for a portable scene.

To list instance IDs and check a model from the command line, run

```sh
bin/ldraw-mujoco inspect data/models-annotated/106-1.mpd
bin/ldraw-mujoco check data/models-annotated/106-1.mpd
```

`inspect` prints a JSON inventory of all placed parts and submodels, including
IDs, parent IDs and source lines. It needs the source model and its external
submodel files, but no parts library or mesh compilation. `check` finds a
model's defects one kind at a time, interpenetrating parts first, and names
their source lines (see [Check a model stage by stage](#check-a-model-stage-by-stage)).

## IDs and selecting instances

IDs use **zero-based type-1 placement indices through the full input tree**.
For 106-1, `0` is the car, `0/46` is one wheel assembly, and `0/46/1` is its
tyre. Identical parts at different placements have different IDs. Comments,
STEP lines and geometric primitives do not count as placements. `root` names
the input model itself; a standalone DAT has one physical occurrence, `0`.

IDs remain unchanged when selecting subsets.
They identify occurrences in a particular source tree, not permanent part
identities across source edits. Keep the source/dependency hashes from the
inventory or import report alongside IDs.

Use `--section SECTION[:ID]` to select an instance and its descendants:

- A subsection name is accepted only when it has **one placed instance**.
- Repeated subsections require **`section:id`**, even when the repetitions
  come from repeated ancestors. An ambiguous name lists complete selectors.
- Repeat `--section` to include several instances, including different submodels.
- Selecting a parent and its child includes each occurrence only once.
- An unplaced definition cannot be selected; no standalone copy is invented.

```sh
# One uniquely named car instance, including its child submodels.
bin/ldraw-mujoco check data/models-annotated/106-1.mpd --section "106 - car.ldr"

# One specific wheel and the uniquely named minifigure.
bin/ldraw-mujoco check data/models-annotated/106-1.mpd \
  --section "106 - wheel assembly.ldr:0/46" --section "106 - Minifig.ldr"
```

In Python, pass `sections=[...]` to `import_ldraw`, `check`, `interference` or
`support`.

Selecting `106 - wheel assembly.ldr` by name is ambiguous: its IDs are
`0/19`, `0/46`, `0/47`, `0/48` and `0/49`. Use, for example,
`"106 - wheel assembly.ldr:0/46"` to select one. Bare IDs are not accepted.
Names are case-insensitive, and a qualified name must match its instance: the
minifigure is `"106 - Minifig.ldr:1"`, not `"106 - Minifig.ldr:0/46"`.
All selected geometry keeps its composed source placement and inherited colors.
One shared vertical offset puts the lowest
selected point on the ground; relative placement is preserved.

## One body per part

Every included physical part occurrence gets its own body. Physical parts are
the placed library DATs, including shortcuts and embedded DATs. A brick's
studs, faces, primitives and geometric subparts stay within that brick, and
selection never splits them. Sections never decide how bodies attach to each
other: their mated connectors do (see
[Connections](#connections-studs-pins-and-hinges)). Bodies without mated
connectors have free joints under the world. Model and submodel instances are
identified containers without bodies of their own.

For 106-1 that gives 65 bodies: 8 free roots, 47 parts rigidly attached to them
and 10 hinged ones, such as the five wheel rims turning on the car's pins.
Importing only the car gives 55 bodies, and a selected wheel instance two.

## Connections: studs, pins and hinges

Bodies attach where pyldraw3 confirms that their connectors mate.
Connector features come from library primitives and the LDCad shadow library
(`--shadow` or `LDCAD_SHADOW_LIB`). Each mated pair becomes the MuJoCo equivalent:

| Mated connectors | MuJoCo |
|---|---|
| Stud in a stud receptacle, tyre on a rim, axle in an axle hole | Rigid: a child body without a joint |
| Pin or axle in a round hole, bar in a clip, hinge fingers | Hinge joint about the connector axis |
| LDCad generic connector with free placement (ball sockets) | Ball joint at the connector |

Connected bodies form one tree under a free root. Two connectors on different
axes, such as two pins, hold two bodies rigidly. A hinge or ball joint that
would close a loop becomes a `connect` equality constraint with a contact
exclusion. MuJoCo does not compute contacts between bodies that are rigidly
attached, nor between a jointed body and its parent.

The report adds:

- `bodies[].parent` and `bodies[].joint` (`free`, `rigid`, `hinge`, `ball`).
- `links`: each attachment's bodies, kind, anchor and axis in meters, contact
  count, and the part IDs that carry it. `constraint` is `tree` for the body
  tree and `loop` for equality constraints.
- `connections`: contact counts by status and connector kind, and
  `unlinked_parts`, the parts without a confirmed mate.

The modeling is deliberately simple:

- Rigid links never break: there is no clutch limit.
- Every hinge and ball joint has the same uncalibrated friction torque, held
  without creep, so posed hinges and limbs stay put while wheels need a push.
- LDCad's `slide` option is an editing aid, not a physical freedom, so links
  never slide.
- Only connectors that pyldraw3 confirms count; heuristic matches are reported
  but not used.
- Parts placed with real scale or shear have no connectors, as pyldraw3 rules.
- A stud seats in the whole square cavity of a 1 × 1 brick or arch (87087,
  88292) at any turn about the stud, as in any other socket. pyldraw3 1.7.0
  types those cavities as pin holes; the importer adds the stud receptacle they
  lack ([workaround 4](https://github.com/anteloc/ldraw-mujoco/blob/v0.5.0/docs/architecture.md#pyldraw3-170-workarounds)).
- An axle turns in a round Technic hole (3700, 3702) as a hinge and locks in an
  axle hole. pyldraw3 1.7.0 pairs axles only with axle holes; the importer gives
  every axle a round pin of its radius too ([workaround 5](https://github.com/anteloc/ldraw-mujoco/blob/v0.5.0/docs/architecture.md#pyldraw3-170-workarounds)).

For 106-1, 59 of 65 parts attach. The minifigure's hair, arms and hands, and
one ladder plate, have no confirmed mate. The source scales the arms and hands.

## Shared meshes and connectors

Repeated placements share part-local visual meshes and a convex hull within
one import. Each geom has its own pose and color. A red brick and a blue copy
can therefore use the same visual mesh. Scale, shear, and reflections are baked
into mesh variants. The report's `nmesh` counts the compiled mesh assets.

Look up the connector features for a placed library part in the Python result:

```python
tyre = next(o for o in result.report["occurrences"] if o["id"] == "0/46/1")
ref = tyre["reference"].replace("\\", "/").casefold()
features = result.connections[ref]  # Tuple of pyldraw3 ConnectionFeature objects
coverage = result.report["connection_metadata"][ref]["coverage"]
```

Positions and profile dimensions are in part-local LDU. Each feature carries
its frame, kind, role, and available provenance. The occurrence's
`matrix_ldraw` and `position_ldu` place it in the source assembly. Apply the
coordinate mapping and `scene_offset_m` to locate the point in the initial
MuJoCo scene. A queried library part can have an empty tuple. Embedded and
other document-local DATs have `not_queried` coverage and no dictionary entry,
so they never attach. MuJoCo computes contacts from the placed collision geoms.

The report's `instances` list identifies included model/submodel/part nodes
and their bodies (`null` for containers without direct geometry). `occurrences`
adds part IDs, transforms and geom names; `bodies` maps each body to its owning
`instance_id`. `selected_instances` records the resolved IDs (such as `0/46`). Names of
bodies/geoms derive from full-input IDs, so selection does not renumber them.

## Hold check

A model **holds** when, after a short settling window, no body moves more than
the tolerance for the whole duration. Run it once, right after importing:

```python
data, report = hold(result.model, seconds=5, tolerance=0.002, settle=0.2)
```

- Movement is the largest displacement of any corner of a body's collision
  bounding boxes, checked every 10 ms of simulated time. Rotations count.
- The check stops at the first body beyond the tolerance (it crumbles), so a
  failing model answers quickly. A holding model runs the full duration.
- The first `settle` seconds are reported but not judged. Contacts are soft:
  the scene sinks into its contacts, which alone can move large bodies about
  2 mm. A part that falls and comes to rest
  inside this window is not judged; `settle_displacement_m` and `settle_body`
  show it. `settle=0` checks strictly from the import pose.
- The report lists `moved_bodies` by name and displacement.

A verdict reflects the approximations below and the attachment rules above.
Parts stay together only through their mated connectors, which never break.
A part without a confirmed mate is held by nothing but contacts: studs alone
give no interlock, so such parts fall when only studs held them. "Holds" is
therefore not proof of real-world stability.

For 106-1, one part moves instead of 18 before attachment: the scaled left arm
`1/5`, which has no connectors. Held alone, the car loses its ladder plate
`0/27` (4175), which has no confirmed mate either.

Measured on the 2,175-part Sakura Garden with `--solver cg`: the import takes
49 s, mostly connector matching and meshes. Attachment leaves 15 free roots and
96 degrees of freedom, so the hold check answers in 0.1 s. See
[architecture notes](https://github.com/anteloc/ldraw-mujoco/blob/v0.5.0/docs/architecture.md#hold-check-and-performance).

## Check a model stage by stage

`check` is the tool for fixing generated models. It finds one kind of defect at
a time and names the source lines to edit, with how far to move each one, in
LDU: apply the fixes, run it again, and the next stage gets its turn.

```sh
bin/ldraw-mujoco check MODEL.mpd --library LIBRARY --shadow SHADOW
bin/ldraw-mujoco interference MODEL.mpd --library LIBRARY  # Stage 1 alone: no import needed.
```

```mermaid
flowchart LR
    I["1. interference<br/>exact surfaces, no physics"] --> S["2. support<br/>clusters held by connectors"]
    S -->|both pass| H["3. hold<br/>strict, from the ground"]
    H -->|holds| P([passed])
    S -->|clashes, misaligned or<br/>floating clusters| F["apply the fixes<br/>to the named lines"]
    H -->|moved parts| F
    F --> I
```

1. **interference** lists every pair of placed parts that interpenetrate deeper
   than `--tolerance` (0.5 LDU, CAD rounding), deepest first. Each pair gives
   both parts' IDs, source lines, the `0 //` comment above each line and their
   references, plus the depth, the deepest point and, per part, `push_ldu`: the
   move that takes it out of the other. `lines` ranks the source lines by the
   pairs they are in. It measures the exact LDraw surfaces, not the collision
   hulls: libigl's winding-number signed distance tells how far one part's
   surface reaches into the other's solid, so touching faces and seated studs
   measure zero. It needs only the parts library.
2. **support** imports every placed part as its own body, attached where
   pyldraw3 confirms that connectors mate (sections never imply attachment).
   Each group of parts held together is a cluster; the largest is the model's
   main structure. Every other cluster gets a status:

   | Status | Meaning | Hint | Fails the stage |
   |---|---|---|---|
   | `misaligned` | Its studs or sockets lie 0.5–12 LDU from complementary ones of another cluster, usually after a half-stud or plate-height slip | `move_ldu`, the offset most of them share; `seats` of them then mate with `seat_on`'s line | yes |
   | `floating` | It touches nothing | `drop_ldu`, how far it would fall, `onto` the part it would land on (`null`: the ground) | yes |
   | `loose` | It touches another cluster without connectors holding it | none: hold decides | no |
   | `grounded` | It stands on the ground, the model's lowest level | none | no |

   `unmatched_connectors` counts connectors that coincide but did not mate: a
   connector-matching gap to fix in this tool, not a reason to move the part.
3. **hold** runs the hold check strictly: the model starts on the ground and no
   settle window goes unjudged, so a part that falls at once is named with its
   source line.

Interference and support always both run: one misplaced part usually causes a
clash and a misaligned cluster, and the support move fixes the cause. Hold runs
only when both pass, because one misplaced part makes everything above it
fall; `--all` runs it anyway.

`fixes` ranks the hints across stages, likeliest cause first; the command line
prints the first 15:

- `move` seats a misaligned cluster. Moves come first: seating a cluster also
  clears the clashes it causes.
- `drop` lowers a floating cluster by its `drop_ldu`.
- `push` clears a remaining clash, on the part in the most pairs.

Each hint names the line to edit (`edit`: section, line, `0 //` comment and
reference) and `move_ldu`, the change to that line's position in the line's own
coordinates: its section's frame, which may be turned or mirrored per instance.
When a whole submodel instance moves, the line is its placement in the parent.
`move_world_ldu` gives a support move in the world. Identical hints from the
instances of a repeated submodel merge into one, counted in `instances`, with
those instances' placement lines in `placed_at`. When one line needs different
moves in different instances, the placements, not the line, are off.

For the ldraw-nova gear drive in `tests/data/`, the base sits half a stud off
the rails' stud rows. Moving it 10 LDU seats 12 studs and clears both clashes:

```text
gear-drive.mpd failed at interference. Wrote output/gear-drive/check
  interference: 2 interpenetrating pairs
     2.07 LDU  line 22 base: 6 x 6 base  x  line 25 rail_-24_-40: 1 x 6 rail bonded across both bearing towers
     2.07 LDU  line 22 base: 6 x 6 base  x  line 27 rail_-24_40: 1 x 6 rail bonded across both bearing towers
  support: 2 clusters (1 main, 1 misaligned)
  fixes (1, likeliest first):
    move line 22 base: 6 x 6 base (frame.ldr) by [0, 0, 10] LDU (placed at lines 8): seats 12 on line 25
```

`check` writes `output/STEM/check/` (or `--output-dir`): `check.json` with the
fixes and each stage's report and, once hold ran, the per-part `scene.xml`
and `import.json`. It exits with 0 when every stage passes. To see the parts a
stage names, render the source model with their lines highlighted, for example
with ldraw-xray. In
Python, `check(path, library=..., shadows=[...])` returns the same report;
`interference(path, library=...)` and `support(path, library=..., shadows=[...])`
return their stage's.

Pass the libraries a model was built with. For an ldraw-nova model:

```sh
bin/ldraw-mujoco check output/TASK/ai-NAME.mpd \
  --library data/ldraw --shadow data/offLibShadow
```

The other ldraw-nova fixtures in the ldraw-mujoco repository's `tests/data/` (not shipped with ldraw-nova): the African baobab fails at
interference with 24 pairs (leaf sprays crossing their neighbours or the leaf
plate above, and arch feet yawed 45° into each other on a cone), and its fixed
revision passes every stage, as does the fixed gear drive. In the 7,427-part
grand cathedral, interference finds 162 pairs, and support finds flying
buttresses half a stud off the plaza's studs, rose-window plates off theirs,
and a cross floating above the west front.

Interference trusts each part's face orientation (BFC): a part with inconsistent
winding can hide an overlap. Depths are sampled about 1 LDU apart and are good to
about half of that; seated studs and flush faces measure up to about 0.12 LDU.

## Configuration

- Library: `--library`, else `LDRAW_DIR`. One of them is required; there is no default.
- Shadows: repeat `--shadow`, or set `LDCAD_SHADOW_LIB` to paths separated by
  the platform path separator. One of them is required; there is no default.
  `--no-shadow` or Python `shadows=[]` checks without external connector
  metadata, so far fewer parts attach.
- Physics: timestep 1 ms, gravity −9.81 m/s², density 1050 kg/m³, sliding
  friction 0.6 and joint friction 0.01 N·m (enough to hold poses; wheels need a
  push). These uncalibrated assumptions are constants in `importer.py`. To
  experiment, edit MuJoCo's own objects: the returned `result.spec`
  (`spec.option.timestep`, `spec.find_default("collision").geom.friction`),
  then recompile, or the compiled model (`model.geom_friction`,
  `model.dof_frictionloss`).
- Solver: Newton (MuJoCo's default) by default. Use `--solver cg` (Python:
  `solver="cg"`) for thousands of touching parts that do not attach. They form a
  huge contact island, where Newton needs 13–39 s per step and CG under 0.5 s.
  Newton stays faster for small scenes.
- Each part has detailed colored visual meshes and one convex collision hull.
  Hulls leave out stud primitives (pyldraw3's `stud*` rule), so stacked parts
  start face to face instead of overlapping by a stud height. Hull contacts use
  MuJoCo multi-point collision (`multiccd`) with a 0.2 mm margin. With a single
  contact point per pair, stacked meshes sink into each other. A hull fills gear
  teeth and hollows, so the hulls of two meshing gears overlap: parts held
  together by connectors do not collide where their hulls overlap more than
  0.2 mm at import (listed in the report's `excluded_hull_overlaps`). Loose
  parts keep such contacts, which may be their only support. Gears do not mesh,
  so a gear train under load is held by joint friction alone.
  Only hulls contribute mass/inertia. Inline faces in LDR assemblies are collected
  into in-memory DAT parts without changing source files. Their IDs end in
  `inline` (e.g. `0/inline`), leaving source placement IDs unchanged. Each face
  collection is one body with one hull. It must span
  a 3D volume. Like other document-local DATs, face collections have no
  connectors and never attach. Texture images remain unsupported; use
  geometry-based patterns.
- Missing DAT references can resolve to a unique document-local section named
  `PREFIX - reference.dat`, after exact document and library lookup fail. The
  import report records these aliases and warnings; ambiguous matches fail.
- Full source assembly references must resolve for indexing. Geometry is built
  only for selected part occurrences, and only selected parts attach to each
  other. Connector metadata decides attachment and joints, never attachment
  strength.

## Development and reproduction

These commands are for the ldraw-mujoco repository itself, in a separate checkout; they do not apply inside ldraw-nova.

```sh
uv run python examples/106-1.py
uv run pytest -q
uv run ruff check .
```

The example exports the full model, the car, the minifigure and a selected
wheel with the minifigure. It writes inventories, reports and hold checks
under `output/106-1/`. See [architecture notes](https://github.com/anteloc/ldraw-mujoco/blob/v0.5.0/docs/architecture.md) for the
conventions, tests and continuation guidance.

To reproduce the 10,000-body acceptance run on macOS or Linux, run
`uv run python examples/repeated_bricks.py`. It builds a spaced grid of
2 × 4 bricks, checks that they share two meshes, and takes one physics step.
The input and measured import time and peak process memory are in
`output/repeated-bricks/`.

Code follows the existing GPL-3.0-or-later license; documentation follows the
existing CC-BY-SA-4.0 notice. LDraw models, parts and shadows retain their own
licenses; 106-1 credits Michael Heidemann. The occurrence-path convention was
adapted from Carlos Antelo's [ldraw-mecha](https://github.com/anteloc/ldraw-mecha)
documentation (2026, CC BY-SA 4.0); here, selecting an instance preserves its
full-input ID and coordinate frame. There is no runtime dependency on that
project.
