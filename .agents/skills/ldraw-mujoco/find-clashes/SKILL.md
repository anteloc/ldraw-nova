---
name: find-clashes
description: 'The interference stage and the fast `ldraw-mujoco interference` command: every pair of placed parts that interpenetrate deeper than `--tolerance` (0.5 LDU), deepest first, with both parts'' lines, `0 //` comments, depth, deepest point, per-part `push_ldu` and the `lines` ranking; measured on exact LDraw surfaces with libigl winding-number signed distance (studs included, touching faces and seated studs measure zero). Covers its report (`--report`, interference.json), sampling accuracy, BFC limits, timings on large models and why collision hulls or FCL are not used. Use when a model''s parts may overlap (leaves, foliage, SNOT, curved shells) or for a quick clash pass that needs only the parts library.'
---

# Find interpenetrating parts

The interference stage lists every pair of placed parts that interpenetrate
deeper than the tolerance, deepest first, with both parts' source lines and the
move that takes each part out of the other. It is the first stage of `check`,
and `ldraw-mujoco interference` runs it alone: no physics import, only the
parts library, so it is the fast first pass on a model.

## Run it

From ldraw-nova's root:

```sh
bin/ldraw-mujoco interference output/TASK/ai-NAME.mpd \
  --library data/ldraw --report output/TASK/interference.json
```

| Option | Default | Use |
|---|---|---|
| `--library LIBRARY` | `LDRAW_DIR`; required | parts library the model was built with |
| `--section SECTION[:ID]` | whole model | only the selected submodel instances (see [select-sections](../select-sections/SKILL.md)) |
| `--tolerance TOLERANCE` | 0.5 | LDU of overlap that is CAD rounding |
| `--report REPORT` | `output/INPUT_STEM/interference.json` | where the JSON report goes |

It exits non-zero when it finds pairs. Inside `check`, the same report is
`stages.interference` in `check.json`.

## Read the report

Each entry of `pairs`:

| Field | Meaning |
|---|---|
| `depth_ldu` | how deep the parts interpenetrate (the larger of the two directions) |
| `deepest_point_ldu` | where, in LDraw world coordinates |
| `parts` | both parts: `id`, `section`, `line`, `comment` (the `0 //` line above), `reference`, and `push_ldu`, the move that takes this part out of the other |

`lines` ranks the source lines by the pairs they are in (`pairs`,
`max_depth_ldu`). A line in many pairs is usually the misplaced one. The report
also gives `occurrence_count`, `candidate_pairs` (pairs whose bounds overlap),
`tolerance_ldu`, `spacing_ldu` and `assumptions`.

In `check`, a clash whose line belongs to a misaligned or floating cluster gets
no push hint: the support move or drop fixes it. Every other clash gets one
push, on the part in the most pairs (see [fix-defects](../fix-defects/SKILL.md)).

## What it measures

It measures the exact LDraw surfaces, studs included, never the collision
hulls, which fill cavities. libigl's winding-number signed distance tells how
far one part's surface reaches into the other's solid:

- For each pair whose world bounds overlap, it samples one part's surface
  inside the overlap, about 1 LDU apart plus the vertices there, and measures
  those points against the other part.
- Touching faces measure zero, and a seated stud lies in its socket's cavity,
  outside the solid. Seated studs and flush faces measure up to about 0.12 LDU.
- Depths are sampled about 1 LDU apart and are good to about half of that.
- Anything up to the tolerance, 0.5 LDU, is CAD rounding.

**Limit:** inside and outside come from each part's face orientation (BFC). A
part with inconsistent winding (not BFC certified) can hide an overlap.

## What it typically finds in generated models

Measured on ldraw-nova models:

| Model | Pairs deeper than 0.5 LDU |
|---|---|
| African baobab (77 parts) | 24: arch feet yawed 45° into each other on a cone, 2.37 LDU; sibling leaf sprays 0.95–1.77; sprays into the leaf plate above 1.58 |
| 19 other living-arboretum trees (40–118 parts) | 0 (coconut palm) to 78 (Italian cypress); 18 of 19 have some |
| Sakura Garden (2,175 parts) | 18: a rock 3.06 LDU into round bricks, bridge arches 1.7 LDU into ground plates, a visitor 1.2–1.35 LDU into the bridge |
| Gear drive | 2: the base, half a stud off the rails, 2.07 LDU into both lower rails |
| Grand cathedral (7,427 parts) | 162 |

Foliage, curved shells, parts yawed on single studs and half-stud slips are the
usual causes. In the baobab, the next deepest pairs after the 24 real ones were
parts seated on their studs, at 0.09–0.12 LDU.

## Speed

Each unique part mesh keeps one libigl tree, reused by all its occurrences. The
baobab's check takes about 1 s after loading; the arboretum trees 1.6–3.9 s
each; the whole 7,427-part grand cathedral 11 s. Bounds are compared per pair
in Python.

## Why not hulls or FCL

- MuJoCo cannot see these clashes: a filled convex hull makes a 3-leaf spray a
  disc, and rigidly attached parts never collide.
- python-fcl through trimesh reported flush-stacked and side-by-side boxes as
  colliding, with per-triangle depths of 0–20 LDU, and missed a part hidden
  inside another.
- Convex decomposition is approximate, tuned per part and slow.

An exact triangle-triangle test found the same 24 baobab pairs independently.

## Source docs

Verbatim copies, for details not covered above:

- [README.md](references/README.md)
- [docs/architecture.md](references/docs-architecture.md)
