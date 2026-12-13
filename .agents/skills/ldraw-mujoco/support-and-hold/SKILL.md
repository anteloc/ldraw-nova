---
name: support-and-hold
description: 'The support and hold stages: how parts attach where pyldraw3 confirms connectors mate (studs, tyres, axles in axle holes rigid; pins, clips, hinge fingers and axles in round holes hinge; ball sockets ball joints; loops as `connect` equalities), how clusters get the statuses misaligned (`move_ldu`, `seats`), floating (`drop_ldu`, `onto`), loose or grounded, what `unmatched_connectors` and unlinked parts mean, and how the strict hold test (from the ground, 2 mm tolerance, 5 s, stop at the first mover) names falling parts. Covers `--solver cg` for thousands of touching parts, the pyldraw3 1.7.0 workarounds and the meshing-gear hull exclusion. Use when check reports misaligned, floating or loose clusters or moved bodies, or when a part should attach but does not.'
---

# Support and hold: off-stud, floating and falling parts

The support stage groups parts by the connectors that really mate and says
which groups sit off their studs or float; the hold stage then runs MuJoCo
physics from the ground and names the first parts that fall. Use this skill to
read their reports and to understand why a part does or does not attach.

## How parts attach

Every placed part (library DAT, shortcut or embedded DAT) is its own body.
Sections never decide attachment: only connectors that pyldraw3 confirms as
mated do. Connector features come from library primitives and the LDCad shadow
library (`--shadow`).

| Mated connectors | MuJoCo |
|---|---|
| Stud in a stud receptacle, tyre on a rim, axle in an axle hole | Rigid: a child body without a joint |
| Pin or axle in a round hole, bar in a clip, hinge fingers | Hinge joint about the connector axis |
| LDCad generic connector with free placement (ball sockets) | Ball joint at the connector |

All contacts between two bodies combine into one link:

- Any rigid contact makes the pair rigid.
- Hinges stay a hinge only when collinear: axes within 2° and anchors within
  1 LDU of the axis line. Two pins on different axes lock two beams together.
- Balls must share one center.
- A hinge or ball joint that would close a loop becomes a `connect` equality
  constraint with a contact exclusion.

Matching tolerates 0.5 LDU of CAD rounding. Studs that mate hold rigidly in any
orientation, SNOT included, and never break. A stud without a confirmed mate
gives no interlock. LDCad's `slide` is ignored, so links never slide.

## Support: clusters and statuses

Each group of parts held together is a cluster; the largest is the model's main
structure (`main`). Every other cluster gets a status:

| Status | Meaning | Hint | Fails the stage |
|---|---|---|---|
| `misaligned` | Its studs or sockets lie 0.5–12 LDU from complementary ones of another cluster, usually after a half-stud or plate-height slip | `move_ldu`, the offset most of them share; `seats` of them then mate with `seat_on`'s line | yes |
| `floating` | It touches nothing | `drop_ldu`, how far it would fall, `onto` the part it would land on (`null`: the ground) | yes |
| `loose` | It touches another cluster without connectors holding it | none: hold decides | no |
| `grounded` | It stands on the ground, the model's lowest level | none | no |

A cluster in `stages.support.clusters` of `check.json` carries:

| Field | Meaning |
|---|---|
| `size`, `lines` | parts in the cluster and their source lines |
| `root`, `edit` | its root part, and the line to edit to move it (a submodel's placement line when a whole instance moves) |
| `placed_at` | the placement line of the submodel instance it lies in |
| `status`, `grounded`, `touching` | its classification |
| `move_ldu`, `move_world_ldu` | the fix in the edit line's own coordinates, and in the world |
| `seats`, `seat_on` / `drop_ldu`, `onto` | the evidence for a move / a drop |
| `unmatched_connectors` | connectors that coincide but did not mate |

The stage also reports `ground_ldu`, `statuses` (counts per status) and
`passed`.

`unmatched_connectors` is a connector-matching gap to fix in the tool, not a
reason to move the part.

## Hold: what falls

`check` runs hold only when interference and support pass (or with `--all`),
because one misplaced part makes everything above it fall. In `check` it runs
strictly: the model starts on the ground and there is no settle window, so a
part that falls at once is named with its source line.

- Movement is the largest displacement of any corner of a body's collision
  bounding boxes, checked every 10 ms of simulated time; rotations count.
- It stops at the first body beyond the tolerance (2 mm), so a failing model
  answers quickly. A holding model runs the full duration (`--seconds`,
  default 5).
- `stages.hold` gives `holds`, `held_s`, `max_displacement_m`, `moved_bodies`
  (name and displacement) and `moved_parts` (the same movers with their IDs,
  source lines and comments), plus `solver` and `numerically_valid`.

### Solver

Newton (the default) suits most scenes. Use `--solver cg` for thousands of
touching parts that do not attach: they form one huge contact island where
Newton needs 13–39 s per step and CG under 0.5 s.

## Why a part does not attach, or falls

- **No confirmed mate.** A part held only by contacts falls when only studs
  held it. The import report lists these in `connections.unlinked_parts`.
- **Scale or shear.** Parts placed with real scale or shear have no connectors
  (106-1's minifigure arms and hands).
- **Document-local DATs** and inline-face collections have no connectors and
  never attach.
- **Recessed sockets.** pyldraw3's strict stud check wants the stud's base on
  the receptacle part's bounding-box face, so recessed sockets fail even when
  stud and socket align exactly, for example 1 × 4 plates mounted sideways
  (SNOT) onto part 2672. This gap stays on purpose.
- **Gears do not mesh.** A gear train under load is held by joint friction
  alone.
- **Hinged lids** can swing through their parent's rigid cluster; joint
  friction (0.01 N·m) normally prevents it.

### Gaps the tool already corrects

pyldraw3 1.7.0 has five gaps that `connections.py` corrects on the placed
features, only ever adding or correcting features:

1. Rotations rounded by up to 1e-2 use the nearest proper rotation, so their
   LDCad features count.
2. LDCad stud sockets point the other way from pyldraw3's expectation; they are
   reversed.
3. Square LDCad sockets (1 × N parts) seat round studs.
4. The deep square cavity of 1 × 1 bricks and arches (87087, 88292) seats a
   stud at any turn. Before this, the baobab's 12 arches and elbows standing on
   single studs, yawed 45° or rolled 16°, left the crown in 13 free clusters.
5. An axle turns as a hinge in a round Technic hole (3700, 3702) and still locks
   in an axle hole. Before this, the gear drive's shafts floated.

### Meshing gears and hulls

Collision hulls fill gear teeth and hollows, so the hulls of two meshing gears
overlap. Parts held together by connectors (one body tree) whose hulls overlap
more than 0.2 mm at import do not collide; the report lists them in
`excluded_hull_overlaps`. Loose parts keep such contacts, which may be their
only support. A real clash inside one cluster therefore loses its push in
physics, but the interference stage still reports it.

## Measured examples

- Gear drive: the base half a stud off the rails is a misaligned cluster;
  moving it 10 LDU seats 12 studs. The fixed revision's shafts hinge in their
  bearings and hold.
- Baobab, fixed: one cluster, moves at most 0.11 mm in 5 s from the ground.
- Grand cathedral: flying buttresses half a stud off the plaza's studs,
  rose-window plates off theirs, and a cross floating above the west front.
- Sakura Garden: 15 free roots, 96 degrees of freedom; 7 bodies fall.

## Source docs

Verbatim copies, for details not covered above:

- [README.md](references/README.md)
- [docs/architecture.md](references/docs-architecture.md)
