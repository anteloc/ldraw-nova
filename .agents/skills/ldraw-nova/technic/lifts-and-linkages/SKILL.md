---
name: lifts-and-linkages
description: 'Technic lifts, links and indexed controls: orientation-preserving (parallelogram) lifts, paddles, pawls and indexing, and the surroundings a mechanism needs to work. Use when building a lifting arm, four-bar linkage, lever, ratchet, pawl or indexed control.'
---

# Technic lifts, links and indexed controls

Build platforms, loaders, service hatches and control details from linkages: an orientation-preserving (parallelogram) lift, paddles and pawls, and the surroundings a mechanism needs. Source case: the Chiron studies in `examples/technic-studies/`. Port placement and checks are in the parent [technic](../SKILL.md) skill.

## Orientation-preserving lift

The Chiron wing study is a parallelogram: two fixed pivot axes, equal cranks, and a strut carrying the wing between the crank pins. The four sides are nominally **40 LDU in the linkage's YZ plane**, with revolute axes along X. The payload keeps its orientation as the arms rotate.

- **Measure in the motion plane.** One source check reports 72.111 LDU because its two points are also 60 LDU apart along X: that is not the crank radius. Measure from the axis in the motion plane before choosing beam lengths or moving a pivot.
- **It follows an arc.** At the source's 0.4-radian endpoint the platform moves about (0,-15.863,+0.984) LDU: it does not rise in a straight line. Design clearance for rise and sideways drift.
- Two rear rods of about 120 LDU close onto short links of about 40 LDU. Preserve those endpoint relationships and the assembly branch when changing a pose. Never stretch rods or flip the linkage across a toggle to fit a picture.
- The **upper pivot is assumed fixed** in the studied rig; the complete key-driven wing-tilt mechanism is not established. The clearance study (no crossings through 0.40 rad, crossings at 0.45) is source-specific, not a guaranteed range.

For a cargo platform: keep the linkage core, add a real frame that fixes both pivots, lateral support for a wider deck, and an accessible actuation interface. That is an adaptation needing its own build and review, not an exported recipe.

Declare the intended movement with a `mechanism` contract (`pivots`, `dof`) so `build` checks it in the built pose ([technic](../SKILL.md)). A rectangle of single-pin joints folds: that is exactly what a lift wants and a frame does not.

## Paddles, pawls and indexing

The Chiron stepper has a rocking paddle, hinged left/right pawls, a ratchet, knob shafts and rotary catches.

- Each pawl pivot travels with the rocker, and the pawl turns relative to that moving pivot. Preserve the actual pin joints and room for the return stroke.
- The saved rig keys `paddle` and `shift` independently: a paddle stroke alone leaves the ratchet still. The driving pawl sweeps about 69.3°, short of a 90° index; detent completion and rubber-band return are assumed. An animation is not evidence that the pawl advances the catch.
- Study part roles and access; keep missing drive, return and detent relations explicit. A directly accessible selector may be easier to adapt than this incompletely studied stepper (gearbox selectors: [transmissions](../transmissions/SKILL.md)).

## Mechanism surroundings are part of the construction

- A cutaway helps read pins and link lengths but removes obstacles and sometimes mounts. Compare it with the parent before deciding where a panel, beam, stop or neighbouring shaft can go.
- An MPD section boundary is not necessarily a physical assembly boundary: the source car's moving door mirrors sit outside its door sections.
- For a new lift or hatch, list payload, links, pivots, fixed holders, actuator and surrounding frame. Inspect attachments that cross submodel boundaries, then check the whole dressed model. Keep the chosen pose and intended action readable without claiming the source's animation coverage.

## Source docs

Verbatim copies, for details not covered above:

- [docs/agent/guides/mechanism-patterns/lifts-and-linkages.md](references/docs-agent-guides-mechanism-patterns-lifts-and-linkages.md)
