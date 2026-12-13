---
name: ldraw-mujoco
description: 'Finds and fixes geometrical and structural defects in LDraw models (.mpd, .ldr, .dat), such as ldraw-nova''s generated ai-NAME.mpd, with the ldraw-mujoco CLI: `check` runs interference (parts that interpenetrate, measured on exact LDraw surfaces), support (misaligned, floating, loose or grounded clusters of parts held by mated studs, pins and hinges) and a strict MuJoCo hold test, then names the source lines to edit with moves in LDU (`fixes`: move, drop, push). Covers install (`./setup.sh` provides `bin/ldraw-mujoco`), running it from ldraw-nova (`bin/ldraw-mujoco check ... --library data/ldraw --shadow data/offLibShadow`), the required libraries (`--library`/LDRAW_DIR, `--shadow`/LDCAD_SHADOW_LIB, no defaults), exit codes and outputs (check.json). Use when checking a built LDraw or ldraw-nova model for clashing, off-stud, floating or falling parts, or before delivering one.'
---

# ldraw-mujoco: find and fix defects in LDraw models

ldraw-mujoco checks LDraw models (`.mpd`, `.ldr`, `.dat`) for parts that
interpenetrate, sit off their studs, float or fall, and names the source lines
to fix, with how far to move each one in LDU. Use it on a model ldraw-nova has
built (`output/TASK/ai-NAME.mpd`): nova's own checks compare boxes and skip
foliage pairs, so a model can pass them while its parts cut through each other.

Underneath, one pyldraw3 → MuJoCo `MjSpec` builder imports every physical part
as its own body, attached where its LDraw connectors mate: studs hold rigidly;
pins, clips and hinges turn.

## In Nova

Nova provisions `bin/ldraw-mujoco`. Use `./ldraw-agent review PLAN --no-render` for interference after placement changes, `review PLAN --mujoco` for stability questions and `review ai-NAME.mpd --final` for delivery. When the hold fails, inspect the reported xray boards or replay a headless recipe. The standalone checkout commands below are also available for tool development.

## Install

In ldraw-nova, `./setup.sh` installs the pinned release into `bin/ldraw-mujoco`
(its own isolated environment under `bin/uv-tools/`); no other checkout or
install is needed. `./ldraw-agent doctor` reports it. To develop the tool
itself, clone ldraw-mujoco separately and run its own `uv sync --locked`.

It needs two libraries and has **no default** for either:

| Library | Flag | Environment variable | ldraw-nova's copy |
|---|---|---|---|
| LDraw parts library (`parts/`, `p/`, `LDConfig.ldr`) | `--library` | `LDRAW_DIR` | `data/ldraw` |
| LDCad shadow library (connector metadata: decides which parts attach) | `--shadow` (repeatable) | `LDCAD_SHADOW_LIB` | `data/offLibShadow` |

Pass the libraries the model was built with, explicitly: an `LDRAW_DIR`
exported in your shell may point at a different library. The parts index is
generated in the user's cache folder (`~/Library/Caches/ldraw-mujoco` on macOS,
`~/.cache/ldraw-mujoco` on Linux) without modifying the library. No downloads
occur.

## Check an ldraw-nova model

From ldraw-nova's repository root, after `./ldraw-agent build` has written the
model:

```sh
bin/ldraw-mujoco check output/TASK/ai-NAME.mpd \
  --library data/ldraw --shadow data/offLibShadow --output-dir output/TASK/check
```

Without `--output-dir`, the report goes to `output/STEM/check/` under the
current directory, so pass `--output-dir` to keep it in the model's own task
directory. The command exits with 0 when every stage passes and non-zero when
one fails.

## The three commands

| Command | Does | Needs |
|---|---|---|
| `ldraw-mujoco check MODEL --library L --shadow S` | Stage-by-stage check and ranked fix hints; writes `check.json` | both libraries |
| `ldraw-mujoco interference MODEL --library L` | Stage 1 alone: interpenetrating pairs; fast, no physics import | parts library only |
| `ldraw-mujoco inspect MODEL` | JSON inventory of placed parts and submodels: IDs, parents, source lines | the model and its external submodel files only |

## Stages

`check` finds one kind of defect at a time and names the source lines to edit.
Apply the fixes, run it again, and the next stage gets its turn.

```mermaid
flowchart LR
    I["1. interference<br/>exact surfaces, no physics"] --> S["2. support<br/>clusters held by connectors"]
    S -->|both pass| H["3. hold<br/>strict, from the ground"]
    H -->|holds| P([passed])
    S -->|clashes, misaligned or<br/>floating clusters| F["apply the fixes<br/>to the named lines"]
    H -->|moved parts| F
    F --> I
```

1. **interference**: pairs of placed parts that interpenetrate deeper than
   `--tolerance` (0.5 LDU, CAD rounding), measured on the exact LDraw surfaces.
2. **support**: every part its own body, attached where pyldraw3 confirms that
   connectors mate. Groups held together are clusters; the largest is the main
   structure, and each other one is `misaligned`, `floating`, `loose` or
   `grounded`. Misaligned and floating clusters fail the stage.
3. **hold**: a strict MuJoCo test from the ground. It names the first parts
   that move more than 2 mm in 5 s.

Interference and support always both run: one misplaced part usually causes a
clash and a misaligned cluster, and the support move fixes the cause. Hold runs
only when both pass; `--all` runs it anyway.

## What the reports give you

- Parts are named by **ID** (zero-based placement path such as `0/46/1`),
  **section**, **source line**, the **`0 //` comment** above that line and the
  part **reference**. In an ldraw-nova MPD that comment is
  `<placement id>: <note>`, so the text before the colon is the plan
  placement to edit.
- `fixes` ranks the hints across stages, likeliest cause first: `move` seats a
  misaligned cluster, `drop` lowers a floating one, `push` clears a clash. Each
  gives `move_ldu`, the change to the named line's position in that line's own
  coordinates (its section's frame). The command line prints the first 15.
- LDraw is Y-down and 1 LDU is 0.4 mm. Studs are 20 LDU apart and a plate is
  8 LDU tall, so a `move_ldu` of 10 or 8 usually means a half-stud or
  plate-height slip.

## Which subskill for which task

| Task | Subskill |
|---|---|
| `check` failed: turn its fixes into plan edits and loop until it passes | [fix-defects](fix-defects/SKILL.md) |
| Read interference pairs, run the fast clash pass, judge depths | [find-clashes](find-clashes/SKILL.md) |
| Understand misaligned, floating or loose clusters, falling parts, why a part does not attach | [support-and-hold](support-and-hold/SKILL.md) |
| Check one submodel of a large model, find what an ID is | [select-sections](select-sections/SKILL.md) |
| Script checks or inspect connectors in Python | [python-api](python-api/SKILL.md) |
| Judge how far a pass can be trusted, plan check time on big models | [limits-and-performance](limits-and-performance/SKILL.md) |

A passing check is not proof of real-world stability: rigid links never break,
friction and density are uncalibrated, and gears do not mesh (see
[limits-and-performance](limits-and-performance/SKILL.md)).

## Subskills

Read the one that matches your task:

- [fix-defects](fix-defects/SKILL.md): The check-and-fix loop for a generated model: run `ldraw-mujoco check`, read the failed stage and the ranked `fixes` in check.json (`move` seats a misaligned cluster, `drop` lowers a floating one, `push` clears a clash), find the placement each hint names by its source line and `0 //` comment, apply `move_ldu` in that line's own coordinates (or to a repeated submodel's placement, `placed_at`), rebuild and check again until every stage passes. Covers `--all`, `--output-dir`, `--tolerance`, `--seconds`, `move_world_ldu`, `seats`/`seat_on`, `instances` and the worked gear-drive example. Use when `check` failed and you need to turn its report into edits of an ldraw-nova plan or MPD.
- [find-clashes](find-clashes/SKILL.md): The interference stage and the fast `ldraw-mujoco interference` command: every pair of placed parts that interpenetrate deeper than `--tolerance` (0.5 LDU), deepest first, with both parts' lines, `0 //` comments, depth, deepest point, per-part `push_ldu` and the `lines` ranking; measured on exact LDraw surfaces with libigl winding-number signed distance (studs included, touching faces and seated studs measure zero). Covers its report (`--report`, interference.json), sampling accuracy, BFC limits, timings on large models and why collision hulls or FCL are not used. Use when a model's parts may overlap (leaves, foliage, SNOT, curved shells) or for a quick clash pass that needs only the parts library.
- [support-and-hold](support-and-hold/SKILL.md): The support and hold stages: how parts attach where pyldraw3 confirms connectors mate (studs, tyres, axles in axle holes rigid; pins, clips, hinge fingers and axles in round holes hinge; ball sockets ball joints; loops as `connect` equalities), how clusters get the statuses misaligned (`move_ldu`, `seats`), floating (`drop_ldu`, `onto`), loose or grounded, what `unmatched_connectors` and unlinked parts mean, and how the strict hold test (from the ground, 2 mm tolerance, 5 s, stop at the first mover) names falling parts. Covers `--solver cg` for thousands of touching parts, the pyldraw3 1.7.0 workarounds and the meshing-gear hull exclusion. Use when check reports misaligned, floating or loose clusters or moved bodies, or when a part should attach but does not.
- [select-sections](select-sections/SKILL.md): Instance IDs and section selection: zero-based type-1 placement paths such as `0/46/1`, `root`, `ldraw-mujoco inspect` (a JSON inventory of placed parts and submodels with IDs, parents and source lines), and `--section SECTION[:ID]` to check one submodel instance or a union of instances, with the ambiguity and name/ID mismatch rules. Use when checking only part of a large model, when a report names IDs you need to locate, or when a repeated submodel must be selected by `section:id`.
- [python-api](python-api/SKILL.md): The Python API behind the CLI: `import_ldraw(path, library=..., shadows=[...], sections=[...])` and its result (`model`, `spec`, `report`, `connections`), `ldraw_mujoco.simulation.hold(model, seconds, tolerance, settle)`, `check`, `interference` and `support` functions returning the CLI's reports, editing `result.spec` and recompiling, `spec.to_xml()`, and the import report fields (`bodies`, `links`, `connections`, `unlinked_parts`, `occurrences`, `instances`, `connection_metadata`). Use when scripting checks over several models, looking up a part's connector features, or inspecting why parts attach in Python instead of the CLI.
- [limits-and-performance](limits-and-performance/SKILL.md): What a check does and does not prove, and how long it takes: uncalibrated physics constants (density, friction, joint friction 0.01 N·m, timestep), rigid links that never break, ignored LDCad slides, gears that do not mesh, hull approximations, shadow coverage, scaled parts without connectors, and measured timings (106-1, 6399-1, Sakura Garden, grand cathedral) with where the time goes (connector matching, meshes). Use when judging whether a pass or failure is trustworthy, choosing between `interference` and a full `check` on a large model, or planning check time.

## Source docs

Verbatim copies, for details not covered above:

- [README.md](references/README.md)
