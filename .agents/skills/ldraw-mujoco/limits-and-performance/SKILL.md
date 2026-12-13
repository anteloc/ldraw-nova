---
name: limits-and-performance
description: 'What a check does and does not prove, and how long it takes: uncalibrated physics constants (density, friction, joint friction 0.01 N·m, timestep), rigid links that never break, ignored LDCad slides, gears that do not mesh, hull approximations, shadow coverage, scaled parts without connectors, and measured timings (106-1, 6399-1, Sakura Garden, grand cathedral) with where the time goes (connector matching, meshes). Use when judging whether a pass or failure is trustworthy, choosing between `interference` and a full `check` on a large model, or planning check time.'
---

# Limits and performance

What a pass or a failure from ldraw-mujoco means, and how long a check takes.
Use it before trusting a verdict or before checking a large model.

## What a pass does not prove

"Holds" means no body moved more than 2 mm under approximate physics. It is
not proof of real-world stability:

| Approximation | Consequence |
|---|---|
| Mated studs are rigid links with no clutch limit | joints never break, however heavy the load |
| One uncalibrated joint friction torque (0.01 N·m), as a hard constraint | posed hinges and limbs stay put, wheels need a push; some heavy arms might still swing |
| LDCad `slide` ignored | links never slide |
| Gears do not mesh | a gear train under load is held by joint friction alone |
| One convex collision hull per part, studs left out, cavities filled | hulls of nested or hollow parts overlap; connected pairs overlapping more than 0.2 mm do not collide |
| Density 1050 kg/m³, sliding friction 0.6, timestep 1 ms | uncalibrated constants |
| Soft contacts | the scene sinks into its contacts; large bodies can move about 2 mm |

Connector metadata decides attachment and joints, never attachment strength.
Shadow coverage and its warnings are separate from solid geometry
completeness.

## What a failure can be

- A part without a confirmed mate is held by contacts only and falls when only
  studs held it: check `connections.unlinked_parts` in `import.json`.
- `unmatched_connectors` on a cluster is a matching gap in the tool, not a
  misplaced part.
- Interference trusts each part's face orientation (BFC): a part with
  inconsistent winding can hide an overlap. Depths are good to about half a
  1 LDU sample spacing.
- Recessed sockets (for example 1 × 4 plates mounted sideways onto part 2672)
  fail pyldraw3's strict stud check even when aligned.

See [support-and-hold](../support-and-hold/SKILL.md) for the attachment rules
and [find-clashes](../find-clashes/SKILL.md) for interference.

## How long it takes

Measured with MuJoCo 4.1.0 after the 2026-12-12 speed-ups:

| Model | Parts | Measured |
|---|---|---|
| 106-1 | 65 | 65 bodies: 8 free roots, 47 rigid, 10 hinged |
| Baobab | 77 | interference about 1 s after loading |
| Living-arboretum trees | 40–118 | interference 1.6–3.9 s each |
| Sakura Garden | 2,175 | connector matching 2.3 s; support 1.0 s; hold answers in 0.1 s (15 free roots, 96 DoFs) |
| Grand cathedral | 7,427 | interference 11 s; import 15.3 s (placing connectors 6.6, matching 4.5, bodies 1.4); whole `check` 29 s |

The import's time goes to placing and matching connectors and building meshes.
pyldraw3's matcher is pure Python. Older measurements in the docs (garden import
49 s, 10030-1 matching 19–40 s) predate these speed-ups.

## Choose the pass

- **`interference` first** on a large model: it needs no physics import and
  takes seconds even for thousands of parts.
- **`check`** for the full verdict. Hold runs only after interference and
  support pass, so a model with clashes or misaligned clusters answers fast.
- **`--section`** checks one module at a time (see
  [select-sections](../select-sections/SKILL.md)); there is no cache yet that
  skips unchanged sections when re-checking the whole model.
- **`--solver cg`** when thousands of touching parts do not attach.

Run the hold check once and headless. Never step large scenes in
`mujoco.viewer.launch`: it runs physics continuously, even when paused.

## Removed features

On 2026-12-12 the tool was pruned to `check`, `interference` and `inspect`. The
MCP interpreter, placement editor, viewers, `simulate`, `convert` and the
`hold` command are gone, and so are welding each submodel's parts into one body
and unattached import. `import_ldraw`, `spec.to_xml()` and `hold()` remain in
Python. Ignore older instructions that use the removed commands.

## Source docs

Verbatim copies, for details not covered above:

- [docs/architecture.md](references/docs-architecture.md)
- [README.md](references/README.md)
