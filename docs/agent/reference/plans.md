# Plan format and builder API

## The format

The [JSON schema](../../../ldraw_tools/data/plan.schema.json) is the complete contract. Unknown keys, malformed vectors, mixed position modes, duplicate IDs, unresolved references, invalid colours and nonfinite numbers fail explicitly.

- A plan has `version: 1`, an accurate `author` and ordered `sections`. Its first section is the scene main. An authorized `license` is optional.
- Each section has a unique flat `.ldr` name, a description and `steps`: arrays of placements. It may declare `anchors` and its own author/license.
- A placement has a section-local unique `id`, a real `ref`, a `colour` and exactly one position mode. Add `purpose` when it explains something useful.
- `includes` imports other JSON plans; `assets` imports MPDs or declares flexible sources (below). A section may link a `structure` contract. Paths are relative to the declaring plan, including inside includes. Names must remain unique across all inputs. Includes are loaded once and preserve their authorship; cycles fail.

The schema's optional licence is a general API rule. AI-generated user models must supply `license: "CC-BY-NC"` and the agent/model attribution required by the [delivery contract](../cards/review.md#deliver), including for generated sections loaded through includes. Prefix the root section's `description` with `[AI-GENERATED] ` exactly once to label the internal main-model title. There is no `keywords` or licence-explanation plan field; add the mandatory AI keywords meta and the exact separate `0` comment immediately below each generated licence line during MPD finalization, then review the finalized bytes. The user-facing filename is `ai-NAME.mpd`, named after the model (e.g. `ai-ford-mustang.mpd`).

Refs can be numeric filenames (`3003.dat`), module names (`pillar.ldr`) or category symbols (`@arches.Arch1X6X2WithThickTopAndReinforcedUnderside`). Colours can be palette codes or symbols such as `@colours.Tan`. The builder resolves symbols against the installed library without changing the editable plan.

## Choose a placement

| Position mode | Use it for | Example |
|---|---|---|
| `at` | Explicit coordinates in the containing section | `"at": [0, -24, 40]` |
| `on` (ID) | Stacking curated upright bricks/plates on an earlier placement | `"on": "base"` |
| `on` (object) | Seating any part by a socket on a stud of another part, on any face | `"on": {"to": "core", "face": "-Z", "stud": 0}` |
| `on` (Technic) | A pin or axle in a hole, or a holed part on a pin or axle | `"on": {"to": "beam", "hole": "hole-1", "pin": "grip-0", "side": "+X"}` |
| `join` | A Technic part or section laid on another by matching holes, with its pins inserted | `"join": {"to": "rail", "holes": {"hole-0": "hole-0", "hole-1": "hole-1"}, "side": "+X"}` |
| `under` | Hanging any part by a stud in a socket of the part above | `"under": {"to": "deck", "socket": 0}` |
| `fill` with `at` | Only gaps that no technique or finished piece covers: plain bricks, plates or tiles | `"at": [0, 0, 0], "fill": {"with": "bricks", "size": [12, 9, 2]}` |
| `attach` | Aligning authored module anchors | `"attach": {"to": "lower", "anchor": "seat", "using": "base"}` |
| `snap` | Searching actual connector evidence on a part/submodel | `"snap": {"to": "base", "near": [0, -8, 0]}` |

Orientation: `at` accepts one of `yaw` (degrees about +Y), `orient` or a proper 3×3 `matrix`. `orient: {"up": D, "x": D}` points the part's studs (local -Y) toward `up` and its local +X toward `x`; directions are `+X -X +Y -Y +Z -Z up down` or vectors, and `x` defaults to +X (or +Z when `up` is along X). `on` (ID) requires upright parts, so only `yaw` applies there. `attach` and connector seats set the orientation themselves; `snap` takes `yaw` or `matrix` as its starting orientation. Coordinates use LDU: negative Y is up, stud pitch is 20, brick body height is 24, plate body height is 8.

`on` (ID) supports only the curated upright studded bricks/plates listed by `profiles`. Its optional `offset_studs: [x,z]` uses the support's axes. For example, a 1×1 above a centered 2×2 needs an actual stud offset such as `[0.5,0.5]`.

`on` (object) seats the placed part on one stud of the support:

| Field | Meaning |
|---|---|
| `to` | an earlier placement in this section, or a path such as `module/part` to a part inside a placed module. Parts of an imported section go by their line in it: `tower/@0` is the first |
| `face`, `stud` | the support's stud: the face in the support part's own frame (default `-Y`, the top) and its index on that face, in the order `part` lists them (default 0) |
| `socket`, `socket_face` | the placed part's socket and an optional face filter (default: the first of the outermost sockets) |
| `socket_at`, `socket_axis` | for a placed section: the point of the section that sits on the stud, and the direction its underside faces (default `+Y`) |
| `roll` | degrees about the seated socket's axis, right-handed like `yaw`; omitted, the quarter turn that covers the most studs of the support, square to the grid or to a support at an angle |
| `orient` (beside `on`) | an explicit orientation instead of `roll`; it must make the socket face the stud |

`on` with Technic ports takes `hole` and `pin` port IDs (as `part` lists them under `technic_ports`; each belongs to whichever part has it). By default the two port centres coincide. Along the shared axis, use one of `slide` (LDU along the support port's axis), `end` with `past` (that end of the pin or axle stands `past` LDU beyond the face of the holed part; 0 is flush) or `next_to` with `side` (a holed part sits flush against that neighbour on that side, along the axle). `side` on a pin or axle names the direction the rest of it extends; `flip` turns a holed part end for end; `roll` turns about the axis, and for an axle in a cross hole the builder tries the 45° alternative when `roll` is omitted. The seat must pass the Technic fit rules; a failure names the rule and lists both parts' ports.

`mirror` (`x`, `y` or `z`) on a section placement places a mirrored copy of the section, `NAME-mirror-x.ldr`, built once however often it is placed. LDraw forbids reflected matrices, so each part is placed as its own mirror image: the reflected pose composed with a plane of symmetry of the part (found from its geometry; for shock absorbers and cylinders, from their ports), or its Left/Right partner. A part with a real handedness, such as a worm gear, stops the build.

`recolour` on a section placement places a copy in other colours, `NAME-recolour-14-15-25-71.ldr`: `{"14": 15, "25": 71}` turns yellow parts white and orange ones light grey, also in the sections inside it. The new colour 16 takes the placement's own `colour`. A colour the section does not have stops the build, which then lists those it has. `recolour` is applied before `mirror`.

Both copies keep the original's author, licence and history, say in their title what was changed, and use the original IDs in paths. A section with a generated hose or chain cannot be copied: place that route outside the module.

`join` lays a part or a section on an earlier part. `holes` maps holes of `to` to holes of the placed object (`PART/hole-N` inside a section); `side` is the direction from `to` in which the placed object lies, along the hole axis. Two matched pairs fix the turn; with one pair, `roll` sets it. One connector per pair is inserted, named `ID-pin-0`, `ID-pin-1`…: `pins` chooses it (default `2780.dat`; `3673.dat` for a pivot; an axle-pin such as `43093.dat` for an axle hole; `false` for none) and `pin_colour` its colour. `flip` turns the placed object over. `under` mirrors the stud seat: `socket`/`socket_face` pick the support's socket (default `+Y`, its underside) and `stud`/`face` the placed part's stud (default `-Y`, its top); `stud_at`/`stud_axis` seat a section, and `roll` turns about the socket's axis.

The builder computes the origin `stud - R * socket` from connector data (radius-6 studs and sockets after the contact checker's frame adaptation). It fails with the available faces, studs or sockets when a selection does not exist. The complete build report lists each seat under `seats` with `mated`, the number of the support's studs the part covers.

`attach` aligns both named frames; optional `offset` is in the supporting anchor's axes. Frames contain `at` and an optional proper `matrix`. Anchors describe intended interfaces, so verify the actual mating parts; see [module contracts](#define-module-contracts).

`snap` moves the whole selected part/submodel and checks candidate collisions. It supports explicit leaf/feature selectors and a candidate index; see the [snapping guide](connections.md). Missing metadata or eligible candidates fail explicitly rather than inventing a connection.

With `at`, `repeat: {"count": 8, "step": [40,0,0]}` repeats in the containing section's axes; IDs become `id-0`, `id-1`, and so on. `"count": [n, m]` with two step vectors makes a grid with IDs `id-i-j` at `i * step[0] + j * step[1]`. For conditional patterns, use Python loops instead.

## Fill a gap

`fill` lays plain bricks, plates or tiles. Use it last, only for gaps that no [technique](../guides/advanced-techniques.md), SNOT construction or finished [piece](../../../examples/pieces/README.md) covers, and leave holes for those. Here a corner with its own brickwork and a window are left open, and plates close the floor under its tiles:

```json
{"id": "wall-gap", "colour": 320, "at": [0, 0, 0], "fill": {
  "with": "bricks", "size": [20, 10, 2],
  "holes": [{"at": [0, 0, 0], "size": [2, 9, 2]}, {"at": [6, 1, 0], "size": [6, 7, 2]}]}},
{"id": "floor-gap", "colour": 70, "at": [0, -240, 0], "fill": {
  "with": "plates", "size": [20, 2, 12], "holes": [{"at": [2, 0, 6], "size": [6, 2, 4]}]}}
```

| Field | Meaning |
|---|---|
| `with` | `bricks` (layers of 24 LDU, up to 2 x 8), `plates` (8 LDU, up to 4 x 12) or `tiles` (8 LDU, up to 2 x 6) |
| `size` | `[wide, high, deep]` in studs, layers, studs |
| `walls` | keep only the outline, this many studs thick; without it the area is solid |
| `add` | more boxes `{"at": [x, layer, z], "size": [wide, high, deep]}`, for inner walls or an L-shaped plan; they may lie outside `size` |
| `holes` | boxes of the same form, taken out last; a hole that meets nothing stops the build |

- **Corner:** the placement's `at` is the lower left front corner of the fill, in LDU; it grows toward +X, up and +Z. Boxes count studs and layers from there. A [building piece](../../../examples/pieces/README.md) for a hole at `[x, y, 0]` in a brick wall goes at `[20 * x, -24 * y, 0]` from the corner.
- **Turning:** `yaw`, `orient`, `matrix` and `repeat` turn or copy the whole fill about its corner. With `"orient": {"up": "-Z"}` the layers grow toward the front, for a skin on side studs: the third number of `size` then counts upward.
- **Strength:** the builder keeps seams apart and ties the parts together. It needs something to work with: two layers for a floor of plates, a full layer above an opening, plates below tiles.
- **Stacking:** a fill on another of the same shape and material, in the same section, continues its bond.
- **Names:** `fill` replaces `ref`; the parts are `ID-LAYER-NUMBER`, from layer 0 at the bottom, so `"on": {"to": "wall-gap-9-0"}` works.

## Grow the model when needed

The [bridge](../../../examples/plan-basics/bridge.plan.json) demonstrates reusable colour-inheriting pillars. The [Copper Lane plans](../../../examples/copper-lane/scene.plan.json) demonstrate includes, module anchors and a larger scene. Keep module origins and connection surfaces clear, and check each module before composing it with neighbors.

Use colour 16 inside reusable submodels only when an explicit ancestor colour resolves every visible leaf. Colour 24 is for edges, not placements. Subassemblies belong in embedded `.ldr` blocks; classified imported `.dat` parts retain geometry, transforms and attribution and count as single physical leaves. Avoid loose external models, library-name shadowing, duplicate placements and dependency cycles.

Use `extract --section NAME --namespace UNIQUE --output output/assets/NAME.mpd` to copy an attributed dependency closure from a reference. Keep its `.manifest.json` and use the returned `root` name in the plan. Extraction may retain invalid source for review: check its diagnostics before reuse. Explicit BFC/rotation repairs are recorded changes, not physical certification.

## Use Python for calculations

The [Python example](../../../examples/plan-basics/python_api.py) produces a four-brick tower and preserves its editable plan:

```sh
.venv/bin/python examples/plan-basics/python_api.py
./ldraw-agent review output/tower.mpd
```

For larger procedural patterns, see the [Copper Lane generator](../../../examples/copper-lane/generate.py). Generate ordinary dictionaries and lists, keeping geometry fixes in the generator so rebuilding preserves them.

| API | Purpose |
|---|---|
| `builder.load_plan(path)` | Resolve relative includes/assets and preserve headers |
| `builder.build_plan(plan, parts)` | Produce serialized text, parsed model and source diagnostics |
| `workflow.build_checked(plan, parts, **geometry_options)` | Run geometry and declared structural checks; return text, model and combined report |
| `builder.rotation(axis, degrees)` | Compute a proper rotation |
| `common.get_parts()` | Load the configured parts library and shadow metadata |
| `geometry.analyze_geometry(model, parts, ...)` | Inspect geometry and connection evidence independently |

`build_plan` prepares declared flexible assets but does not run full assembly geometry or structural contracts. Use `load_plan` followed by `build_checked` for the complete build path, and check its report before writing output. `ldraw.Model`, `Piece`, `Matrix` and `Vector` also remain available from pyldraw3; validate serialized bytes when using them directly. Do not add a second parser/serializer.

The builder emits UTF-8 without BOM, CRLF, headers, comments and steps. It supports rigid placement of real parts, including SNOT orientations; physical verification has narrower coverage. New part geometry, model polygons, textures/data and local colours need the additional review described in [LDraw rules](ldraw.md) and [validation](validation.md).

## Define module contracts

Before populating parts, record each module's purpose, approximate envelope, local origin, attachment frames, inherited palette, construction steps, and review status. For a building, start with the street/base, then separate each floor, façade detail, roof, interior and landscaping. Keep the main section short enough to read in one screen.

In JSON plans, a section can expose named **anchor frames**:

```json
"anchors": {
  "base": {"at": [0, 8, 0]},
  "next": {"at": [0, -160, 0]}
}
```

These match Copper Lane's floor plate: its underside is at +8, while its cornice top is at -160. The resulting storey pitch is 168 LDU. Frames may have an explicit proper `matrix`; omitted matrices are identity. Keep the interface clear of decorative geometry and leave actual attachment studs/sockets accessible.

A containing section can place a floor and attach another:

```json
[
  {"id":"lower", "ref":"lane-ground.ldr", "colour":19, "at":[0,-8,0]},
  {"id":"upper", "ref":"lane-upper.ldr", "colour":19,
   "attach":{"to":"lower", "anchor":"next", "using":"base"}}
]
```

The builder solves `T_moving = T_support × A_support × T_offset × inverse(A_moving)`. All matrices act on column vectors. Optional `attach.offset` is in the supporting anchor's axes. The target ID must already exist in this section, including earlier steps. `attach` sets both position and orientation: do not combine it with `at`, `on`, `yaw`, `matrix`, or `repeat`. Anchors are authored assembly interfaces, **not inferred mechanical connectors**. Check the parts at each interface.

## Compose plans and repeat structure

A main plan can use `"includes": ["buildings.plan.json"]`; that plan can include `details.plan.json`. Paths resolve relative to the file declaring them, each file loads once, cycles fail, and duplicate section names fail. The first section of the root plan remains the MPD main. Each module retains its own author/licence unless it explicitly supplies section-level values.

Use `"assets": ["assets/clock.mpd"]` to embed an extracted MPD's definitions. Assets resolve relative to their declaring plan and retain original headers. Names must not collide with generated sections, other assets, or the official library. Final validation checks the combined source and inherited colours. Place an asset's section like any module, with inspected `at` coordinates or `on` with `socket_at`; named anchors are currently declared on generated JSON sections. Only the sections that the model uses are built in; the rest of an asset, such as an exploded view, stays out.

For a regular row:

```json
{"id":"roof-slope", "ref":"3039.dat", "colour":320,
 "at":[-140,-24,-130], "repeat":{"count":8,"step":[40,0,0]}}
```

This expands to IDs `roof-slope-0` through `roof-slope-7`. `step` is a translation in the containing section's axes, in LDU; it does not rotate with `yaw`. Repetition is supported with `at` only. Use an included submodel for a repeated multi-part construction. Use a small Python generator for conditional openings, different floor counts, and parameterized patterns; serialize through `build_plan`, not a handwritten LDraw parser.

## Snap in a plan

Build the supplied example:

```sh
./ldraw-agent build examples/plan-basics/shadow-snap.plan.json --output output/shadow-snap.mpd
```

A plan snap searches connector candidates instead of naming one stud:

```json
{"id":"cap", "ref":"cap.ldr", "colour":1,
 "snap":{"to":"base", "near":[0,-8,0], "moving_leaf":0, "fixed_leaf":0}}
```

`to` names an earlier placement in the same section. `near` is an initial position in that section's coordinates and guides ranking; it defaults to the support's position. Optional `yaw` or `matrix` supplies the initial orientation. The solver determines the final pose. `moving_leaf` and `fixed_leaf` default to zero and select physical leaves within the moving and supporting references. Both can refer to complete submodels; the entire moving reference is repositioned rigidly. Modules are built in dependency order, while the first declared section remains the MPD root.

Optional `moving_feature`, `fixed_feature`, and `candidate` make interface selection explicit. A plan snap checks up to 100 distinct candidates. It fails for absent interfaces, invalid leaf indices or a selected body collision. `snap` cannot coexist with `at`, `on`, `attach`, `offset_studs`, or `repeat`. Ordinary plan validation still applies. Keep edits in the plan when rebuilding generated models.

Python entry points are `connection_report`, `snap_report`, and `apply_snap` in `ldraw_tools.connectivity`. The existing `ldraw_tools.geometry.snap` remains a list-returning convenience wrapper; use `snap_report` to retain coverage and search-limit information.

## Declared checks and flexible placements

Use named inline [structure contracts](technic.md#name-the-intended-connections) for new work; numeric external contracts remain supported. A section's `mechanism` (`ground`, `input` or `inputs`, `outputs`, `pivots`, `dof`, all placement paths) declares what should move; `build` checks it against the built pose ([Technic card](../cards/technic.md#declare-what-should-move)). Both build and review execute declared checks. [Flexible placements and generated assets](flex.md) document named endpoints, mounted-wheel ownership, source paths, caching, output measurements and compatibility with existing MPD assets.

