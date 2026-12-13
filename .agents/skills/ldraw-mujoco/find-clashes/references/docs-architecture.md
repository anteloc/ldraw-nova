# Import architecture and continuation notes

> Developer notes of the ldraw-mujoco repository; its checkout commands (`uv sync`, `uv run ...`) do not apply in ldraw-nova, which runs `bin/ldraw-mujoco`.

## Why one MjSpec builder

| Approach | Advantages | Costs |
|---|---|---|
| Generate MJCF first | Readable artifact; loads in any MuJoCo tool; reproducible input | XML generation and asset handling; changes require regeneration |
| Build MjSpec in Python | Directly consumes parsed geometry; editable before compilation; convenient experiments | Depends on the construction API; still needs explicit physics modeling |
| Selected: MjSpec with MJCF export | One implementation serves Python and portable-file workflows | Round-trip validation is needed |

Both routes compile through MuJoCo's model specification, so neither supplies
more accurate physics by itself. We pin MuJoCo 4.1.0 (the `mujoco-core` bindings,
without viewers or renderers) and pyldraw3 1.7.0 and
test both routes. Inline mesh arrays allow one XML file to contain the complete
scene; the exported XML has no runtime dependency on LDraw libraries.

## Data flow

`library` builds a cached read-through library view and calls pyldraw3's index
generator. `Parts.add_connection_shadow()` loads the LDCad shadow libraries given by
`shadows` (CLI: `--shadow`), else by `LDCAD_SHADOW_LIB`. There is no default:
`library.shadow_sources` raises instead, and `check` resolves them before its
first stage. Original data is read-only.

`geometry.Document` uses pyldraw3 to parse source documents and resolve their
namespace. External local LDRs and embedded DATs are supported. Ambiguous
external section names fail explicitly. If an exact DAT reference is absent
from both the document and library, a unique document-local section ending in
` - reference.dat` supplies its geometry. This narrowly handles partially
namespaced MPDs without editing their source. Ambiguous suffix matches fail;
malformed library parts do not trigger fallback. Reports retain the original
reference and IDs, and record `reference_aliases` plus `embedded_dat_alias`
warnings, including aliases encountered inside DAT geometry. Assembly traversal uses
`Model.iter_occurrences()` with embedded DATs excluded from assembly expansion;
a DAT is one physical occurrence even when it contains many primitives.

`geometry.Surfaces` consumes parsed triangles, quads and references. It expands
part geometry in local coordinates, splits each quad into two triangles, and
caches those surfaces by reference. It propagates colors, BFC winding and
INVERTNEXT, and reverses faces for reflected transforms. Lines and conditional
line control points are excluded. Degenerate faces are counted and omitted.
TEXMAP/DATA fail explicitly. Assembly-level inline faces are collected into one
in-memory DAT leaf per section, retaining parsed records and BFC state. Source
files remain unchanged. Existing references stay in their assembly, so they are
not duplicated or absorbed into the generated hull. Each generated occurrence
has an `inline` path suffix (`inline` at root), a null source line and
`generated: inline_faces` in the inventory. Source type-1 IDs stay unchanged.
The generated leaf follows normal selection and inherits ancestor transforms,
colours and INVERTNEXT. It cannot be edited as a source type-1 line; edit its
parent placement instead. The face collection is one rigid part with its own
body. Like other parts, its points must span a 3D hull (no invented thickness
for planar-only collections).

`meshes.MeshAssets` registers meshes once per import, keyed by normalized DAT
reference and the linear transform baked into its vertices. Rigid placements
use a body-relative geom pose and the canonical part mesh. An orthogonal
reflection uses a shared X-reflected variant plus a proper rotation. Other
affine matrices are baked in full, including the scale and shear in the
sample's arms and hands. The rigid check allows only floating-point roundoff.
Both vertices and poses use the proper coordinate rotation into MuJoCo and a
length scale of 0.0004 m/LDU.

Each shape has one trimesh convex hull. Every occurrence references it from
a group 3 geom, contributing its own contacts, mass, and inertia. Winding
variants share the same hull.

NetworkX is an explicit dependency for trimesh’s hull winding/normal repair
path. MuJoCo handles the hulls' local mesh offsets, inertial frames and
combination into each body's mass distribution. We avoid custom inertia
formulas and signed-volume assumptions about open LDraw meshes.

The hull leaves out faces reached through stud primitives, following
pyldraw3's own rule (a referenced file stem starting with `stud`). A filled
hull cannot receive a stud, so a stud would start 1.6 mm inside the part above
and push it away. Without studs, stacked parts start face to face. Visual
meshes keep their studs. The extreme points of the full surface, studs
included, give the placed bounds and the common ground offset.

Hull geoms have a 0.2 mm contact margin, and the scene enables MuJoCo's
multi-point convex collision (`multiccd`). With one contact point per mesh
pair (MuJoCo's default), a five-high stack of mesh boxes telescoped 39 mm in
1 s, while the same boxes as primitives sank 3 mm. With `multiccd` and the
margin, the mesh stack sank 1.45 mm. The importer's `solver` option (default
`newton`) sets MuJoCo's constraint solver.

Visual meshes group faces by their source color, keeping inherited color 16
as a separate group for per-geom RGBA. Placement-path BFC inversion selects
the visual winding. Visual geoms have zero mass and disabled contacts.
Shell-mode visual meshes support planar patches. A lone triangle is subdivided
in its plane to satisfy MuJoCo's four-vertex minimum.

Part geoms use two MJCF default classes, so the exported XML states each
assumption once. `collision` holds the hull settings: group 3, density,
sliding friction, condim and the contact margin. `visual` holds group 0 and
disabled contacts. Each visual geom still carries `mass="0"` itself. MuJoCo
3.5's XML writer drops a zero mass or density from a default class and never
saves `compiler/inertiagrouprange`. Without the per-geom zero mass, a
reloaded scene would weigh visuals at density 1000. The XML round-trip test
catches this.

Each physical group is a body at its original anchor with identity initial
orientation. Bodies without mated connectors are world-parented free bodies;
attached bodies nest under them (see
[Connections and attachment](#connections-and-attachment)). The native compiled
model is returned alongside the editable spec. Changes to the spec take effect
on the next compilation.

`ImportedModel.connections` holds pyldraw3's part-local feature tuples for the
selected library DATs, keyed by normalized reference. Reports carry coverage
and diagnostics once per reference. Document-local DATs take precedence over
library names for geometry and retain explicit unqueried connector coverage.

`import_ldraw` works in three phases:

1. `_place` places every occurrence and registers its meshes.
2. `connections.py` links bodies by their mated connectors.
3. `_build_bodies` builds the bodies, parents first, adding each
   occurrence's geoms.

The rest of `import_ldraw` assembles the report. Body
creation waits because a body's parent depends on the connections of all
parts.

## Connections and attachment

`connections.mated_contacts` hands pyldraw3 its own placed occurrences
(`OccurrenceGeometry` in a `ModelInspection`) and calls
`connection_contacts()`, pyldraw3's matcher. Only `confirmed` contacts attach
bodies; heuristic-only matches are counted in the report. Each contact then
becomes a link:

| Mated connectors | Link | MuJoCo |
|---|---|---|
| stud ↔ stud receptacle, rim seat ↔ tyre bead | rigid (clutch, press fit) | child body without a joint |
| axle ↔ axle hole (both cross-sections axle or square) | rigid | child body without a joint |
| pin ↔ pin hole (also an axle in a round hole), bar ↔ clip, hinge fingers | hinge about the first feature's axis | `hinge` joint |
| generic with free placement | ball at the first feature | `ball` joint |
| generic, aligned | rigid | child body without a joint |

LDCad's `slide` option lets an editor slide parts together. It is not a
physical freedom: friction holds the axial position, so links never slide.

All contacts between two bodies combine into one link:

- Any rigid contact makes the pair rigid.
- Hinges stay a hinge only when they are collinear: axes within 2° (pyldraw3's
  angular tolerance) and anchors within 1 LDU of the axis line.
- Balls must share one center. A ball on a hinge axis leaves the hinge.
- Anything else is rigid. Two pins on different axes lock two beams together.

`connections.forest` picks the body trees with Kruskal's algorithm, using
networkx's `UnionFind` and `bfs_edges` in an explicit link order, and taking
rigid links first. Rigidly connected bodies therefore form exactly rigid
clusters. A rigid link never closes a loop, and a joint inside one cluster is
locked and dropped. A joint between clusters that other links already join
closes a loop. It becomes a `connect` equality constraint at its anchor, plus a
contact exclusion for the two bodies. Each tree is rooted at its lowest body
index, which in source order is the car rather than one of its wheels. Edges
point away from the root.

The importer builds the trees under the world:

- Roots get a free joint. Children are placed relative to their parent.
- Every body keeps the world orientation at import, so a child's frame is its
  parent's frame shifted to the child's origin.
- Hinge and ball joints sit at the link's anchor and carry
  `frictionloss=JOINT_FRICTION` (0.01 N·m).

MuJoCo already filters the contacts that attachment would otherwise create.
Bodies without joints between them share a weld group and never collide. A
jointed body does not collide with its parent's weld group, which this
experiment confirmed: a hinged child did not collide with a body rigidly
attached to its parent. Wheels therefore turn inside their mudguards' filled
hulls. The price is that a hinged lid can swing through its parent's rigid
cluster, which its joint friction normally prevents.

**Joint friction must be a hard constraint.** At MuJoCo's default friction
impedance (`solimpfriction` 0.9), a constant load makes a joint creep instead
of sticking:

| Hinge friction setup | 12 cm beam, 4.75 N·mm load, tip travel in 5 s | 106-1 car wheels, rotation in 5 s |
|---|---|---|
| Default impedance 0.9 | 72.6 mm | 87–95 mrad |
| Default impedance 0.9, `noslip_iterations=10` | 0.0 mm | 86–99 mrad |
| Impedance 0.999 | 0.73 mm | 0.13–0.16 mrad |
| Impedance 0.9999 (`HARD_FRICTION`) | 0.07 mm | 0.008–0.010 mrad |

The value of the friction above the load made no difference, so the creep
comes from the soft constraint, not from the friction value. Noslip fixed a
single hinge but not the car's coupled wheels, ground contacts and free root.
The maximum impedance fixes both, so joints use it. A friction limit below the
load still lets the joint swing (a 3 N·mm limit gave 190 mm of tip travel).

### pyldraw3 1.7.0 workarounds

pyldraw3 1.7.0 (the latest release) has five gaps that hide most stud
connections in real models and every Technic axle bearing. `connections.py` corrects each one on the placed
features, before pyldraw3's own matcher runs. Each is marked for removal once
pyldraw3 handles it.

1. **Rounded rotations void authored features.** A placement more than 1e-6
   from orthonormal gives LDCad features zero confidence. In 10030-1, 2,959 of
   3,037 placements are rounded by 1e-6 to 1e-2. `_rotation` uses the nearest
   rotation, the SVD polar factor, which keeps reflections, when the source
   matrix is within 1e-2 of it. Real scale or shear stays and still voids the
   features: 106-1's minifigure arms and hands, at 2.9 %, never attach.
2. **LDCad sockets point the other way.** LDCad authors a stud and its socket
   along the same local -Y axis, so a mated pair is co-located and
   co-directional. pyldraw3's strict stud check wants the socket axis opposing
   the stud, like its primitive tube receptacles. As a result only tubes ever
   matched.
3. **Square sockets never seat round studs.** LDCad's 1 × N and 1 × 1 sockets
   are square (`secs=S 6 4`). pyldraw3 mates only identical section shapes.

4. **Deep 1 × 1 sockets are pin holes.** 1 × 1 bricks and arches (87087,
   88292; 207 shadow files) author their whole square cavity as one socket,
   `[gender=F] [caps=one] [secs=S 6 20]`. pyldraw3's `_is_stud_shaped` accepts
   only a cylinder about 4 LDU long, so the cavity becomes a `PIN_HOLE` that no
   stud mates. A 1 × 1 brick on a single stud therefore never attached, at any
   angle. In the ldraw-nova baobab, the 12 arches, junctions and elbows standing
   on single studs, yawed 45° or rolled 16°, left the crown in 13 free clusters
   that fell off the trunk at once.

5. **Axles never turn in round holes.** pyldraw3's kind table mates an axle
   only with an axle hole and a pin only with a pin hole. An axle through the
   round hole of a Technic brick or beam (3700, 3702) is Technic's ordinary
   bearing, yet it never mated. In ldraw-nova's gear drive both shafts floated
   and dropped 2.4 mm in 20 ms; LDCad authors both sides at radius 6
   (`[secs=A 6 160]` for 3707, `R 6` holes), and the geometry matched exactly.

`_socket` fixes the second and third gap. It reverses an LDCad
`STUD_RECEPTACLE`'s axis with a proper rotation and moves its position to the
other end unless it is centered, so the physical extent is unchanged. It also
turns square sections round.

`_stud_cavity` fixes the fourth. For an LDCad female cylinder with one rigid
section of radius 6 and a closed far end, it adds a 4 LDU stud receptacle at the
opening, which `_socket` then converts like any other. The pin hole stays:
pin-like males (studs authored longer than 4 LDU) already mate it. Replacing it
instead lost 87 pin contacts in 6399-1 and 34 connected parts. Added, it only
gains, measured with `data/ldraw` and `data/offLibShadow`:

| Model | Before | With workaround 4 |
|---|---|---|
| 106-1 | 143 contacts, 59 of 65 parts connected, 8 free roots | 145 contacts, 59 connected, 8 free roots; every hold verdict unchanged |
| 6399-1 | 1,903 contacts, 711 of 788 connected, 136 free roots | 1,973 contacts, 716 connected, 122 free roots |
| 10030-1 | 12,697 contacts, 2,840 of 3,037 connected, 366 free roots | 12,813 contacts, 2,852 connected, 351 free roots |
| ldraw-nova baobab | 13 free clusters, crumbles in 10 ms | 1 cluster, holds 5 s (0.11 mm) |

`_axle_pin` fixes the fifth, also additively: every axle also offers a round
pin of the same radius, with rotation free, so it turns as a hinge in a round
hole and still locks rigidly in an axle hole. 106-1 and 6399-1 are unchanged.
10030-1 gains 71 pin contacts (2,037), 2,867 of 3,037 parts connected and 351
→ 316 free roots. ldraw-nova's gear drive then forms one tree: each shaft
hinges in one bearing and closes a loop through the other, and it holds.

`_placed` also replaces `inspect_model`'s exact bounds. Those transform every
expanded point in pure Python and took 72 % of its time. `_placed` transforms
the 8 local box corners instead, because the bounds only guide pyldraw3's
search for candidate pairs.

Matching uses a 0.5 LDU (0.2 mm) tolerance instead of pyldraw3's 0.25 LDU.
Rounded source positions miss the default: a 1 × 4 plate in 6399-1 sits
0.33 LDU off its studs. Studs are 20 LDU apart, so the wider tolerance cannot
pair the wrong stud. It linked 26 more parts in 6399-1, 8 in 10030-1 and none
in 106-1.

| Model | pyldraw3 as is | With the workarounds and 0.5 LDU |
|---|---|---|
| 106-1, 65 parts | 53 contacts, 37 parts connected | 143 contacts, 59 parts connected |
| 6399-1, 788 parts | not measured | 1,903 contacts, 711 parts connected |
| 10030-1, 3,037 parts | 97 contacts, 73 parts connected, 42 s | 12,697 contacts, 2,840 parts connected, 8 s placing + 19–40 s matching |

The 10030-1 matching time varied between runs of the same code.

One gap remains on purpose, because closing it would need matching rules of
our own. pyldraw3's strict stud check wants the stud's base on the receptacle
part's bounding-box face. Recessed sockets fail it even when stud and socket
align exactly, for example 1 × 4 plates mounted sideways (SNOT) onto 6399-1's
part 2672.

Draft upstream reports (not filed):

- *Strict stud matching ignores LDCad socket direction*: LDCad `SNAP_CYL`
  female stud sockets extend along the same -Y as studs (for example plate
  3022 `[gender=F] [secs=R 6 4] [pos=0 8 0]`). `_strict_stud_candidate`
  requires `-stud.axis·receptacle.axis ≈ 1`, so shadow-only stud pairs never
  match.
- *Round studs never mate square LDCad sockets*:
  `_cylindrical_profiles_compatible` requires the same section shape, but
  LDCad's 1 × N plates and bricks (3710, 3024, 3004 via `s/3004s01.dat`)
  define square `S 6` sockets that accept round `R 6` studs.
- *Deep stud sockets are typed as pin holes*: `_is_stud_shaped` requires a
  length of 4 ± 0.5 LDU, so LDCad's 1 × 1 brick and arch cavities
  (`[gender=F] [caps=one] [secs=S 6 20]`, e.g. 87087, 88292) become `PIN_HOLE`
  and never seat a stud. A female radius-6 cylinder with a closed end receives a
  stud at its opening whatever its depth.
- *Axles never mate round holes*: `_KIND_PAIRS` lacks `(AXLE, PIN_HOLE)`, so
  an axle through a Technic brick's or beam's round hole (`A 6` in `R 6`)
  is never a revolute contact, though LDCad snaps it.
- *Authored features are voided by rounded rotations*:
  `_transform_invalidates_metadata` rejects any mismatch or shear above 1e-6,
  which most real models exceed. A tolerance near 1e-2, or snapping to the
  nearest rotation, keeps them. `inspect_model` would also be faster with
  vectorized bounds.

## Instance selection and body boundaries

The inventory is built from pyldraw3's parsed type-1 placements. Enumerate each
section's placements from zero and join their indices with `/` through the
assembly tree. `root` is the model container; `0/46/1` is a particular tyre
inside wheel `0/46` inside car `0`. Repeated uses of a subsection get distinct
paths, even when their ancestor sections are also repeated. DAT references
stop inventory expansion: their internal references supply geometry only.
Empty assembly containers retain IDs but receive no massless free body.

`inspect_ldraw(path)` / `ldraw-mujoco inspect INPUT` returns a JSON inventory
without compiling meshes. It includes all placed nodes with parent IDs,
references, source sections/lines, and source-file hashes. The hierarchy must
resolve and be acyclic. Unplaced definitions appear in `available_sections`
but have no occurrence ID. A standalone DAT gets a synthetic root and part `0`.

`sections=["name.ldr", "106 - wheel assembly.ldr:0/46", ...]` (repeat `--section`) resolves each selector
to an instance ID. A name alone must identify exactly one placed model/submodel;
repeated sections require `section:id`. The section name must match that instance,
and bare IDs are rejected. Ambiguous names list complete `section:id` choices;
unknown/unplaced selections and mismatched names/IDs fail with actionable errors.
Part IDs cannot be used as submodel selectors. Filter physical occurrences by
selected path prefixes, including descendants only once when selections
intersect. Only selected part geometry is resolved and meshed. The full assembly
namespace is still indexed, so missing external assembly files block indexing.

pyldraw3's `Model.iter_occurrences()` composes placements and inherited colors.
Filtering its results preserves the original paths, BFC reference ownership
and source transforms. Selection never creates a standalone definition copy or
renumbers IDs. IDs are scoped to the full source tree/revision, with hashes
recording that revision; editing/regrouping placements can change identities.
This adapts the ldraw-mecha path convention, while deliberately retaining full
input IDs and coordinates when selecting subsets.

Every physical part occurrence is its own body, at the part's origin. The
LDraw tree is source organization, not a MuJoCo body tree: bodies nest only by
their mated connectors (see [Connections and attachment](#connections-and-attachment)).
Embedded DATs and library shortcuts remain single physical parts. Geom and
body names contain part IDs. Reports map the canonical IDs to those names and
retain the source hierarchy for external callers. One shared offset brings the
lowest selected point onto the ground, preserving relative
source placements.

## Hold check and performance

The goal is one evaluation right after import: if a model holds still for a
set time (default 5 s), treat it as not crumbling.

`hold(model, seconds=5, tolerance=0.002, settle=0.2)`, also the last stage of
`check`, works in three steps:

1. It steps through the settle window. The displacement there is reported as
   `settle_displacement_m` and `settle_body` (`null` when nothing moved), but
   is not judged.
2. It takes the settled pose as the reference. Every 10 ms of simulated time,
   which is one `mj_step(model, data, nstep=…)` call, it measures each body's
   largest displacement of any corner of its colliding geoms' bounding boxes
   (`geom_aabb`), so rotations count.
3. It stops at the first body beyond the tolerance, or after `seconds`.

Measurements on a 2,175-part garden (MuJoCo 3.5.0, Apple silicon) explain the
design. They were taken with the importer as it was before this change.

| Individual parts, before | Measured |
|---|---|
| Bodies, DoFs | 2,175 free bodies, nv 13,050 |
| Contacts at t=0 | 8,119 contacts, 32,476 constraint rows, one island |
| Hull overlap at t=0 | max 11.2 mm; 2,606 contacts deeper than 0.1 mm |
| `mj_step` with Newton | 6–17 s; 99.9 % in the constraint solver, 16 ms collision |
| `mj_step` with CG | 62–130 ms, always at the 100-iteration cap |
| Rendering, 1280×720 | 1.79 M triangles: 38 ms per frame with shadows, 22 ms without |

- **The viewer ran physics.** `mujoco.viewer.launch` steps in real time and,
  even when paused, calls `mj_forward` about every 1 ms under the lock its
  render thread needs. No frame can be faster than one physics call.
- **Newton on one giant island.** Overlapping hulls linked every part into one
  13,050-DoF island, and Newton refactorizes its Hessian each iteration. CG is
  about 150× faster there. Newton is faster for small or loosely connected
  scenes (41 welded bodies: 2.8 vs 5.1 ms per step; 2,500 separate bricks: 7 vs
  12 ms). The island size depends on contacts, not on nv, so the solver is an
  explicit option, not an automatic rule.
- **Nothing came to rest.** Single-point mesh contacts, stud overlaps and the
  lack of clutch made every part move more than 1 mm within 50 ms. A scene
  that never settles never becomes cheaper to step.
- **Attached scenes overflowed MuJoCo's arena.** MuJoCo guesses `mjData`'s
  arena from the DoFs, but its broadphase needs 8 bytes per pair of bodies on
  the arena stack, and a stack overflow is fatal. Free bodies get gigabytes, but
  attachment leaves many bodies with few DoFs. A 2,760-part attached scene
  (nv 78) needed 31 MB of a 19 MB guess, and failed in its first
  `mj_forward`. The importer's `_compile` now raises `<size memory>` to twice
  that need, MuJoCo's 50 % worst-case target. With that, the same scene
  peaked at 30.7 of 60.9 MB and held for 5 s.

Results after this change, for the same garden (wall time of the check after
XML loading):

| Scene | Verdict | Wall time |
|---|---|---|
| Welded, 41 bodies, Newton | crumbles: unattached bamboo stalk moved 3.2 mm right after settling | 3.8 s |
| Individual parts, CG | crumbles: 476 parts beyond 2 mm 10 ms after settling (no clutch) | 38.9 s |

Multi-point contacts raise the individual-parts scene to about 35,000
contacts in 91 islands. CG then needs 0.35–0.41 s per step at the start, and
Newton still needs 13–39 s, so `--solver cg` remains necessary there.

Why settle first: from the import pose, the 1 mm clearance drop (imports then
started 1 mm above the ground) plus
soft-contact tilt of large bodies moved 29 of 41 welded bodies more than 2 mm
by t=0.03 s. After 0.2 s of settling, the median body moved 0.6 mm in the next
3 s, and only bodies that really toppled exceeded 2 mm. The cost is that a
part which falls and comes to rest inside the window is not judged. `settle=0`
gives the strict check.

Deferred:

- **Sleep** (`mjENBL_SLEEP`). A resting body that falls asleep makes steps 27×
  cheaper. But a resting brick keeps jittering at about 5e-4 rad/s, above
  MuJoCo's 1e-4 default sleep tolerance, so it never sleeps. A tolerance of
  1e-3 lets it sleep after 0.15 s, but could freeze parts that are about to tip.

## Interference and the staged check

Generated models (ldraw-nova) can pass their own box checks while parts
interpenetrate: the baobab's leaf sprays cut through each other by up to
1.8 LDU, and nova skips foliage pairs. MuJoCo cannot see this either. A filled
convex hull makes a 3-leaf spray a disc, and rigidly attached parts never
collide. So
`interference.py` is a static check on the exact LDraw surfaces, before physics.

For each pair of occurrences whose world bounds overlap (a sweep along x), it
samples one part's surface inside the overlap, about 1 LDU apart plus the
vertices there, and measures those points against the other part with libigl's
`signed_distance`, whose sign is the fast generalized winding number. The
deepest point inside the other part's solid gives the pair's depth; the larger
of the two directions counts. Both meshes keep every face, studs included, as
triangle soups in LDraw world coordinates, faces outward (placement reflections
and INVERTNEXT reversed as in `_place`). Touching faces measure zero, and a
seated stud lies in its socket's cavity, outside the solid. The report stays in
LDU and names source lines and `0 //` comments, which is what an agent edits.

Why not the obvious alternatives:

- **python-fcl through trimesh** (tried first): its mesh-mesh test reports
  flush-stacked and side-by-side boxes as colliding, with per-triangle depths
  of 0–20 LDU, and finds nothing for a part hidden inside another. Two
  same-height bricks overlapping by 3 LDU meet only along shared planes and
  edges, so no "surfaces cross" rule separates them from touching ones. trimesh
  also hands watertight convex meshes to FCL as solid shapes, mixing semantics.
- **Collision hulls in MuJoCo**: they fill cavities and leaves (see above), and
  contacts inside a weld group are never computed.
- **Convex decomposition** (CoACD, branch `stability-physics`): approximate,
  tuned per part and slow; its depth error is the concavity threshold.

Measured on the baobab (77 parts, 125 overlapping bounds): exactly 24 pairs
deeper than 0.5 LDU, the same at 0.5, 1 and 2 LDU sample spacing (depths
within 0.3 LDU). Arch feet 2.37 LDU, sibling sprays 0.95–1.77, sprays into
the leaf plate above 1.58. The next deepest pairs, parts seated on their
studs, measure 0.09–0.12 LDU. The check takes about 1 s after loading.
An exact triangle-triangle test (numpy, stud faces and coplanar contact
ignored) found the same 24 pairs independently.

Limits: inside and outside come from each part's own face orientation, so a
part with inconsistent winding (not BFC certified) can hide an overlap. Depths
are sampled, good to about half the spacing. Bounds are compared per pair in
Python, which is enough for hundreds of parts (the first measurements below):

| Corpus (ldraw-nova `data/ldraw`) | Parts | Wall time | Pairs deeper than 0.5 LDU |
|---|---|---|---|
| 19 other living-arboretum trees | 40–118 each | 1.6–3.9 s each | 0 (coconut palm) to 78 (Italian cypress); 18 of 19 trees have some |
| sakura-garden | 2,175 (2,797 overlapping bounds) | 69.7 s | 18: a rock 3.06 LDU into round bricks, bridge arches 1.7 LDU into ground plates, a visitor 1.2–1.35 LDU into the bridge |

Normal minifigure joints did not appear in the garden. Since then, each
unique part mesh keeps one libigl tree, reused by all its occurrences: the
whole 7,427-part grand cathedral takes 11 s instead of 184 s (162 pairs).

`checks.check` composes the existing pieces into the debugging loop:
interference and `support.py` (every part its own body; the clusters its
confirmed connectors hold together, each classified as misaligned, floating,
loose or grounded, with move and drop hints), then `hold` only when both pass,
unless asked for all stages. `fixes` ranks the hints across stages; the README's
[check section](../README.md#check-a-model-stage-by-stage) describes them. Hold runs strictly there: no settle window. With hold's
usual 0.2 s settle (and the 1 mm drop imports then had), an unattached
overhanging plate falls and comes to rest unjudged. The attached baobab moves at
most 0.11 mm in 5 s from the ground (0.03 mm after a 0.2 s settle).

## Verification and reproduction

106-1 has 65 physical occurrences across 36 part references, so 65 bodies:
8 free roots, 47 rigid children and 10 hinges (`nbody=66`, `nq=66`, `nv=58`).
Each wheel's rim turns on a pin of the car and carries its tyre rigidly. The
car selection has 55 bodies; one selected wheel instance has two.

Hold verdicts for 106-1, before and after attachment (the first two rows
welded each submodel's direct parts into one body, a mode since removed):

| Scene | Before | Attached |
|---|---|---|
| Full model (default) | crumbles: spare wheel `0/19` fell | holds 5 s, at most 0.02 mm |
| Car only | crumbles: spare wheel fell | holds 5 s |
| Individual parts | crumbles: 18 bodies within 10 ms | 1 body: the scaled left arm `1/5`, which has no connectors |

The 10,000 spaced bricks of `examples/repeated_bricks.py` have no mates, so
they stay free bodies. Placing and matching their connectors adds 8 s to the
import (105 s versus 97 s) and 50 MiB peak memory (445 versus 395 MiB).

6399-1, 788 individual parts, `--solver cg`, `hold` for 5 s:

| | Attached | Unattached (option since removed) |
|---|---|---|
| Import | 19.0 s | 14.7 s |
| Bodies | 136 free roots, 74 hinges, 9 loops | 788 free bodies |
| DoFs (nv) | 890 | 4,728 |
| Contacts at import | 1,662 | 8,092 |
| Verdict | crumbles: 39 bodies moved | crumbles: 440 bodies moved |
| Check wall time | 3.3 s | 11.9 s |

Of the 39 attached movers, 11 are among the 77 parts without a confirmed mate,
for example grille tiles (2412b). The other 28 are attached: 9 roots of small
groups, 13 parts rigidly attached to them, and 6 hinged parts. With welded
submodels, attachment nests one body; the one submodel that falls does so in
both modes during the settle window (18 mm).

```sh
uv sync --locked
uv run python examples/106-1.py
uv run pytest -q --junitxml=output/106-1/tests.xml
uv run ruff check .
```

The example writes portable scenes, import reports, an inventory, initial
views and a `.hold.json` check for each scene. The import report records
input/dependency hashes, versions, attribution, IDs, body/geom mappings,
options, assumptions and shadow diagnostics. Inspect whole and selected scenes
when geometry/body boundaries change.

Interference tests cover flush, touching and rounding contacts (none), a 3 LDU
overlap with its depth and lines, a mirrored placement, a part hidden inside
another, a stud buried in a solid, the CLI exit code, and the baobab's exact 24
pairs; the fixed baobab is clear down to 0.15 LDU. Check tests cover stopping at
interference, `--all`, an attached overhang that holds, an unattached one that
names its falling line, and both baobab revisions. Deep-socket tests attach a
1 × 1 brick on a stud at 0° and 45° and rolled 16° on a side stud, and leave it
free 2 LDU off; the baobab then forms one tree and holds. An axle turns as a
hinge in a round hole, locks in an axle hole and stays free beside one. The
ldraw-nova gear drive's original fails interference (base × lower rails,
2.06 LDU); its fixed revision's shafts hinge in their bearings and hold.

Tests cover placement-path IDs, repeated ancestors, ambiguity and name/ID mismatch errors, unique
names, multiple/overlapping selections, inherited transforms/colors, independent
child bodies, primitive/embedded DAT boundaries, standalone inputs, winding,
planar color patches, missing/cyclic references, stud-free hulls with studded
visuals, and the solver, multiccd and margin options in the XML round trip.
Hold tests cover a resting part, a falling part with and without settling, a
tipping body, invalid arguments and the CLI exit code. Connection tests use
synthetic parts with LDCad shadow metas:

- stacked plates attach rigidly, including with rounded rotations and square
  sockets
- a pin in a hole gives a hinge with hard friction and the expected axis
- one pin between two submodels is a hinge, two pins are rigid
- two pins through two beams close a loop that holds in the imported pose and
  survives the XML round trip
- an overhanging plate holds only when attached
- two built-in pins locking two parts, and `forest()`'s
  ordering, loops and roots

Integration tests verify sample counts, the car's five wheel hinges, positive
mass/inertia, XML round trips (world poses under identical forces), the
attachments of tyres, rims and minifigure legs, and that the
sample gets a valid verdict.

MuJoCo rounds inline XML numbers. Round-trip tests compare geometry to 0.1
micrometer, mass/inertia within serialization tolerances, and free-flight
trajectories under identical forces. Contacts are disabled only in that
trajectory comparison to avoid comparing divergent responses of initially
overlapping convex hulls. Exported scenes retain ordinary contacts. Nearly
symmetric mesh principal-axis frames may differ after compilation, so compare
world geometry rather than those internal frames.

## Lessons retained and next steps

The reference work established several useful boundaries: use pyldraw3 instead
of another parser; preserve library/source attribution; distinguish physical
leaves from geometric primitives; and keep connector evidence, geometry,
collision approximations and physical strength as separate claims. Attachment
now follows pyldraw3's confirmed matches only. The LDCad socket conventions
that needed care are handled by the documented workarounds; no matching
heuristics of our own have been added.

The Technic reference demonstrated rigid grouping and representing articulated
mechanisms with body trees and equality constraints. Attachment uses the same
structure. Its reflection mapping and hand-written approximate inertia formulas
were not carried into this importer.

Use `examples/repeated_bricks.py` to reproduce the 10,000-body asset-sharing
check in a fresh process. Its timing covers source loading through native model
compilation. Peak resident memory includes constructing the data and taking one
step with spaced bricks. Dense contact workloads need separate measurements.

Mixed per-instance modes and support contexts are deferred until explicitly
requested.

A cleanup pass on 2026-11-25 left behaviour unchanged: reports, hold
verdicts and compiled models were identical for every 106-1 scene. It
changed four things:

- the code reuses networkx and the `nstep` stepping of MuJoCo's Python
  bindings;
- geoms use default classes;
- `import_ldraw` is split into phases;
- pyldraw3 pieces and models are keyed by identity instead of `id()`.

Attachment was the chosen answer to clutch. Studs that pyldraw3 confirms as
mated, in any orientation including SNOT, now hold their parts rigidly.
Convex decomposition with hollow receptacles was the alternative; it remains
unneeded. Next steps, in order of expected value:

- **Breakable clutch.** Rigid links never break. To limit them, turn a link
  into a `weld` equality constraint and deactivate it (`eq_active`) when its
  force exceeds a clutch limit. Set the weld's `data` explicitly: MjSpec's
  default puts the anchor at (0, 1, 0), 1 m away.
- **Per-part friction.** One friction torque serves all joints, so the car's
  wheels need a push to roll while some heavy arms may still swing. Free
  wheels versus friction pins would need part-level data, which the connector
  metadata does not carry.
- **Slides.** LDCad's `slide` is ignored. Slide joints need axial limits from
  the overlap of the mated features, or a part slides out of its hole.
- **Faster matching.** pyldraw3's matcher is pure Python: 19–40 s for 3,000
  parts, most of a large model's check.
- **Upstream fixes** for the three pyldraw3 gaps (drafts above). Each fix lets
  one workaround in `connections.py` go.

Imports start on the ground since 2026-12-12. Calibrating contacts (stiffer
`solref`) still lets settling stay well below the tolerance, so that the settle
window can shrink.

## Removed: interpreter, viewers, simulate, convert and hold commands

On 2026-12-12 the project was pruned to the tool agents use to fix generated
models: `check` and its stages, `inspect` and `interference`. Gone are the
MCP-backed interpreter (`execute`, its terminal debugger and placement editor,
`placement_overrides`), the viser browser viewer, the native viewer (`show`,
`hold --viewer`, mjpython), `simulate`, and the `convert` and `hold` commands.
`import_ldraw`, `spec.to_xml()` and `hold()` remain in Python, and
`check` still writes `scene.xml` and `import.json`. The removed code is in git
history before that date.

Also removed on 2026-12-12: welding each submodel instance's direct parts into
one body (`individual_parts=False`, then the default) and unattached import
(`attach=False`). Both were meant for divide-and-conquer checks of large
models: check sections first, then the whole with submodels as rigid "larger
parts". Measured on the 2,175-part Sakura Garden, both imports attached:

| | Import | Bodies | Free roots | nv | Hold (CG) | Verdict |
|---|---|---|---|---|---|---|
| Welded by submodel | 46.3 s | 41 | 1 | 6 | 0.5 s | holds |
| One body per part | 48.8 s | 2,175 | 15 | 96 | 0.1 s | 7 bodies fall |

Rigid attachment already makes the larger parts, from what holds together
rather than from section boundaries; welding saved 5 % of the import, where
the time goes (connector matching, meshes), and hid falling parts. 106-1's car
held welded, but alone it loses its unmated ladder plate `0/27`. Unattached
import made everything fall in a whole-model check. If divide-and-conquer is
needed, `--section` checks sections today; the measured gap is re-checking a
whole model without redoing unchanged sections (per-section caches of
connector matches and interference, keyed by content hash).

The physics settings became constants the same day (`importer.py`: density,
sliding friction, joint friction, timestep), and the ground clearance became 0,
the value `check` already used. The tool never varied them. Experiments edit
MuJoCo's own spec or compiled model instead of passing import arguments.

`snapshot()` and `check`'s `hold.png` went too, and with them pillow and the
need for an OpenGL context (`MUJOCO_GL=egl` or `osmesa` on headless Linux).
Hold stops at the first body that moves 2 mm, so the final pose looked like the
start: on the Sakura Garden, none of its 7 movers could be seen. `check.json`
names the movers by line; ldraw-xray renders them highlighted in the source
model.

## Faster checks: MuJoCo 4.1 and narrower connector matching (2026-12-12)

Profiled on the 7,427-part grand cathedral, a cold import took 79 s: 40 s
building MuJoCo bodies, 28 s matching connectors, 8 s placing them.

- **Building bodies.** In MuJoCo 3.5.0 every `add_body`/`add_geom` cost time
  proportional to the spec built so far (1.9 ms per geom on the cathedral; XML
  parsing behaves the same). MuJoCo 4.1.0 appends in O(1): 8,000 bodies take
  0.05 s instead of 14.6 s. The upgrade needed two code changes, both in the
  changelog: `mjENBL_MULTICCD` is gone (multiccd is on by default since 3.8), and
  equality constraints take `mjNEQDATA` = 12 values (3.17). The dependency is
  `mujoco-core`, the bindings without Studio, Filament or OpenGL.
- **Matching connectors.** pyldraw3 1.7.0 tests every stud of a part against
  every candidate partner, then compares each stud with every socket of it. On
  the 2,175-part Sakura Garden, 98.4 % of 1.6 million stud tests failed its
  entry-face test (the stud lies outside the partner's box grown by the
  tolerance), and almost all of 1.07 million socket comparisons failed on the
  distance from the stud's axis line. `mated_contacts` leaves those out before
  pyldraw3's own tests run: garden 37.9 → 2.3 s, cathedral 28.8 → 5.1 s, with
  contacts identical to `ModelInspection.connection_contacts` on 106-1, the
  garden, the cathedral, the baobab and the gear drive.
- **Support** reuses the import's placed connectors instead of loading the
  library and placing them again: 7.4 → 1.0 s on the garden.

Cathedral import now 15.3 s (placing connectors 6.6, matching 4.5, bodies 1.4);
its whole `check` 67 → 29 s. Verdicts of the Halcyon, spruce, baobab (both
revisions), gear drive (both), 106-1, garden and cathedral match MuJoCo 3.5.0:
the same stages fail with the same interference pairs, support statuses and
movers (the cathedral crumbles at 0.02 s with mostly the same first movers);
holding models move hundredths of a millimetre more or less.

One change needed a modelling rule. 4.x builds multi-point contacts differently
(single-shot multicontact with positive margins, 3.17), and the fixed gear
drive's two meshing gears, whose convex hulls overlap by 1.86 mm (hulls fill gear
teeth), pushed each other with 26 N and turned their hinged shafts: hold failed.
3.5's contact points had happened to balance. Excluding every hull overlap
deeper than 0.2 mm fixed the gears but dropped loose parts resting in hollows
(Sakura Garden movers 7 → 26: lantern roofs, dish 43898 on round brick 3062b;
cathedral 38 → 148). So only pairs in one connected cluster are excluded, where
connectors already hold both parts: it changes the gear drive and nothing else
measured. Deferred refinements: gear trains under load are held by joint
friction alone (gears do not mesh), and a real clash inside one cluster loses its
push in physics (the interference stage still reports it).
