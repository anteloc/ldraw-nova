---
name: ldraw-mujoco
description: >
  Checks LDraw models (.ldr, .mpd, .dat) for physical defects with the
  ldraw-mujoco CLI and Python API: parts that interpenetrate, sit off their
  studs, float, or fall under gravity in MuJoCo. Reports name each part's
  source line and give fixes as moves in LDU to apply to those lines before
  checking again. Every part becomes its own MuJoCo body, attached only where
  pyldraw3 confirms that connectors mate. Covers parts and LDCad shadow library
  setup, the check stages and check.json, applying fix hints, instance IDs and
  --section selectors, inspect and interference, and import_ldraw, hold and
  the editable MjSpec. Use when asked to check, validate, debug or fix a built
  or generated LDraw model, find clashing, floating, misaligned or falling
  parts, test whether a model holds together, or load an LDraw model into
  MuJoCo. Not for rendering images of a model or writing new LDraw files.
license: CC-BY-SA-4.0
compatibility: Needs the ldraw-mujoco command (Python 3.12+), an LDraw parts library and an LDCad shadow library.
---

# ldraw-mujoco: find and fix physical defects in LDraw models

`ldraw-mujoco check` finds one kind of defect at a time in an LDraw model and
names the source lines to edit, with how far to move each one in LDU. Apply
the fixes, run it again, and the next stage gets its turn. Models and
libraries are never modified.

## Before you start

- Run `ldraw-mujoco --help`. Inside the ldraw-mujoco repository, use
  `uv run ldraw-mujoco`. If the command is missing, ask the user to install
  it: `uv tool install --python 3.12 WHEEL_URL`, with the wheel from
  https://github.com/anteloc/ldraw-mujoco/releases/latest. Don't install it
  yourself unless asked.
- Every command except `inspect` needs the LDraw parts library, a folder
  with `parts/`, `p/` and `LDConfig.ldr`: pass `--library DIR` or set
  `LDRAW_DIR`. `check` also needs the LDCad shadow library, the connector
  metadata that decides which parts attach: repeat `--shadow DIR` or set
  `LDCAD_SHADOW_LIB` (paths joined by the platform path separator). There
  are no defaults and nothing is downloaded. If neither is set, ask the user
  where the libraries are.
- Pass the libraries the model was built with. Another library version can
  change part geometry and connectors.
- `--no-shadow` checks without connector metadata, so far fewer parts attach
  and more of them fall. Use it only when told to, and say so in your report.
- Errors are one line on stderr, `ldraw-mujoco: ...`, with exit code 1
  (2 for a malformed command line). The message names what to pass, for
  example `No LDCad shadow library: pass --shadow or LDCAD_SHADOW_LIB`.

## Fix a model

1. Run the check. Pass `--output-dir`, or reports go to
   `output/MODEL_STEM/check/` under the current directory.

   ```sh
   ldraw-mujoco check MODEL.mpd --library LIB --shadow SHADOW --output-dir out/check
   ```

2. Exit code 0 means every stage passed; 1 means a stage failed or, with a
   message on stderr, the check could not run. The command prints a summary
   and writes `check.json`: `passed`, `failed_stage`,
   `fixes` (ranked, likeliest cause first; the summary prints 15) and
   `stages`. Once hold ran, it also writes `scene.xml` (MJCF) and
   `import.json` (the import report).
3. Apply the hints to the source lines, as described in
   [Apply a fix](#apply-a-fix).
4. Run step 1 again. Repeat until it passes: fixing one stage lets the next
   one run.

| Stage | Question | Fails when | Hints |
| --- | --- | --- | --- |
| `interference` | Do parts clip into each other? | A pair interpenetrates deeper than `--tolerance` (0.5 LDU, CAD rounding) | `push` |
| `support` | Is every part held by its connectors? | A cluster of attached parts is `misaligned` or `floating` | `move`, `drop` |
| `hold` | Does it stay put for 5 s? | A body moves more than 2 mm | None: see [Hold failures](#hold-failures) |

Interference and support always both run. Hold runs only when both pass,
because one misplaced part makes everything above it fall; `--all` runs it
anyway. Interference measures the exact LDraw surfaces, studs included:
touching faces and seated studs measure zero.

## Apply a fix

Each entry in `fixes` has:

- `action`: `move` seats a misaligned cluster on the studs or sockets near it.
  `drop` lowers a floating cluster by `drop_ldu` onto the part `onto`
  (`null`: the ground). `push` clears a clash, on the part in the most pairs.
- `edit`: the line to change, with its `section`, `line`, `comment` (the
  `0 //` comment above it), `reference` and instance `id`. `line` is 1-based
  in the file that holds the section: the MPD itself, or a submodel's own
  `.ldr`. When a whole submodel instance moves, `edit` is its placement line
  in the parent.
- `move_ldu`: `[dx, dy, dz]` to add to that line's position, the `x y z`
  after the colour in `1 <colour> x y z a b c d e f g h i <file>`. It is in
  the line's own coordinates, its section's frame, so add it as is even when
  the section is placed turned or mirrored. LDraw −Y is up.
- `instances` and `placed_at`: identical hints from the instances of a
  repeated submodel merge into one. `placed_at` lists the parent's lines that
  place those instances. Editing the line moves it in every instance.

For example, in the ldraw-mujoco test fixture `gear-drive.mpd` the base sits
half a stud off the rails' stud rows:

```text
gear-drive.mpd failed at interference. Wrote out/check
  interference: 2 interpenetrating pairs
     2.07 LDU  line 22 base: 6 x 6 base  x  line 25 rail_-24_-40: 1 x 6 rail ...
     2.07 LDU  line 22 base: 6 x 6 base  x  line 27 rail_-24_40: 1 x 6 rail ...
  support: 2 clusters (1 main, 1 misaligned)
  fixes (1, likeliest first):
    move line 22 base: 6 x 6 base (frame.ldr) by [0, 0, 10] LDU (placed at lines 8): seats 12 on line 25
```

Line 22, `1 71 20 0 0 1 0 0 0 1 0 0 0 1 3958.dat`, becomes
`1 71 20 0 10 1 0 0 0 1 0 0 0 1 3958.dat`. The next check passes all three
stages: the move also cleared both clashes.

Judge each hint before applying it:

- Apply `move` hints first, then check again. Seating a cluster usually
  clears the clashes it causes, so the `push` hints for those pairs go away.
- When one line needs different moves in different instances, the
  placements are off, not the line. Look at the `placed_at` lines instead.
- Not every clash is a mistake. The 106-1 sample, an official set, reports
  its minifigure's hair, hips, arms and hands 0.6–0.93 LDU into their
  neighbours. Before pushing parts that are meant to nest, look at the pair,
  for example rendered with both lines highlighted, and leave designed fits
  alone.
- `loose` clusters (touching another cluster without connectors) and
  `grounded` ones (standing on the model's lowest level) don't fail support.
  The hold stage decides whether they stay.
- `unmatched_connectors` above 0 on a cluster means connectors coincide but
  did not mate. That is a connector-matching gap in ldraw-mujoco, not a
  reason to move the part: report it.
- Change only the position fields unless the fix needs more, such as a
  different part, and then say why.

## Hold failures

The hold stage runs strictly: the model starts on the ground and no settling
time goes unjudged, so a part that falls at once is named. `stages.hold` has
`holds`, `held_s` (when the first body moved) and `moved_parts`, each with
`id`, `section`, `line`, `comment`, `reference` and `displacement_m`.

For each moved part, look up its `id` in the `import.json` list
`connections.unlinked_parts`:

- **Listed:** it has no confirmed mate, so only contacts hold it, and studs
  without a mate give no interlock. Place it so that its connectors mate
  with a neighbour's, or support it from below. Parts placed with real scale
  or shear, and DATs embedded in the model, have no connectors and never
  attach.
- **Not listed:** it moved with the parts attached to it. Find its line in
  `stages.support.clusters[].lines` to see whether its cluster is `loose` or
  whether the main structure itself tips.

A model that holds moved no more than 2 mm in 5 s under approximate physics.
Rigid links never break (there is no clutch limit), every hinge and ball
joint has the same uncalibrated friction, gears do not mesh, and density and
friction are assumptions. Don't present "holds" as proof of real-world
stability.

## Check part of a model

`ldraw-mujoco inspect MODEL.mpd` prints a JSON inventory and needs no
library. Each entry in `instances` has `id`, `parent_id`, `kind` (`model`,
`submodel` or `part`), `reference`, `section`, `line`, `context_comment` and
`source_text`. IDs are zero-based paths of type-1 placements through the
full input: in 106-1, `0` is the car, `0/46` a wheel assembly and `0/46/1`
its tyre; `root` is the input itself. Selection never renumbers IDs, but
editing the source can, so run `inspect` again after edits.

`--section` selects a submodel instance and its descendants, for `check` and
`interference`:

- `--section "106 - car.ldr"`: a name with exactly one placed instance.
- `--section "106 - wheel assembly.ldr:0/46"`: a repeated submodel needs
  `NAME:ID`. An ambiguous name fails and lists every choice:
  `Ambiguous section '106 - wheel assembly.ldr': use SECTION:ID: 106 - wheel assembly.ldr:0/19, ...`
- Repeat `--section` for a union. Bare IDs and part IDs are rejected. Names
  are case-insensitive and must match the ID.

Only the selected parts are imported, so they touch and attach only to each
other. A section checked alone loses whatever held it from outside, and its
lowest point is placed on the ground.

`ldraw-mujoco interference MODEL --library LIB` runs the first stage alone,
without shadows or physics. It writes `output/MODEL_STEM/interference.json`
(or `--report PATH`) and exits with 1 when any pair interpenetrates.

## Large models

- Pass `--solver cg` for thousands of touching parts that do not attach. In
  one such scene Newton, the default, needed 13–39 s per step and CG under
  0.5 s. Newton stays faster for the rest.
- A whole check of a 7,427-part model took about 30 s, and its interference
  stage alone 11 s. Give the command enough time instead of interrupting it.

## Python

```python
from ldraw_mujoco import check, import_ldraw
from ldraw_mujoco.simulation import hold

report = check("model.mpd", library=LIB, shadows=[SHADOW], output_dir="out/check")

result = import_ldraw("model.mpd", library=LIB, shadows=[SHADOW])
data, held = hold(result.model, seconds=5, tolerance=0.002, settle=0.2)
print("holds" if held["holds"] else [body["name"] for body in held["moved_bodies"]])
```

- `check` returns the `check.json` report. `interference(path, library=...)`
  and `support(path, library=..., shadows=[...])` return their stage's
  report; they, `check` and `import_ldraw` take `sections=[...]`.
  `inspect_ldraw(path)` returns the `inspect` inventory.
- `import_ldraw` returns `spec` (an editable `mujoco.MjSpec`), `model`
  (compiled once), `report` (as in `import.json`), `connections` (pyldraw3's
  connector features per library part) and `placed`. Pass `solver="cg"` for
  large unattached scenes.
- `hold` lets the scene settle for 0.2 s unjudged by default; `check` uses
  `settle=0`. Run it once, headless. Don't step large scenes in
  `mujoco.viewer.launch`: it runs physics continuously, even when paused.
- Body names come from IDs and references: `body_0_27_4175_dat` is part
  `0/27`, `4175.dat`. `report["bodies"]` gives each body's `instance_id`,
  `parent` and `joint` (`free`, `rigid`, `hinge` or `ball`), and
  `report["links"]` each attachment with its kind, anchor, axis and parts.
- MuJoCo values are SI. 1 LDU is 0.0004 m, and LDraw `(x, y, z)` maps to
  MuJoCo `(x, z, -y)`. `report["scene_offset_m"]` is the shift that put the
  model on the ground.
- To experiment, edit `result.spec` (for example `spec.option.timestep`) and
  call `result.spec.compile()` for a new model with new `MjData`, or edit the
  compiled model (`model.geom_friction`, `model.dof_frictionloss`).
  `result.spec.to_xml()` returns a self-contained scene.

The [README](https://github.com/anteloc/ldraw-mujoco#readme) documents every
report field, the connector rules and the modelling assumptions.
