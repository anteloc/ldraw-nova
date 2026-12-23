# Connector evidence and snapping

The toolkit loads the supplied `data/offLibShadow/` automatically through pyldraw3. Agents can inspect connector IDs and occupancy, request checked placements, move a complete submodel through one of its leaf connectors, and store snaps in reproducible JSON plans.

For [stage-1 Technic structures](../guides/technic.md), a geometry-fingerprinted registry supplies reviewed `technic:` ports in place of raw mechanical inferences. Pin grips, mixed connector ends, keyed axles and round-hole bearings use seating and occupied-span checks. Invalid seating blocks application. Existing stud/clip/wheel behavior remains available; unsupported Technic interfaces need review and curation.

## Configuration and coverage

```sh
./ldraw-agent doctor
./ldraw-agent part 3001 --limit 40
./ldraw-agent --no-shadow part 3001
./ldraw-agent --shadow ./data/offLibShadow --shadow ./my-shadow part 3001
```

`get_parts()` uses `LDRAW_SHADOW` (paths separated by the platform path separator) when set, otherwise the repository's `data/offLibShadow/` if present. Explicit repeated `--shadow` arguments replace those defaults and preserve registration order; later sources can clear or replace earlier features. `--no-shadow` or Python `get_parts(shadows=[])` disables external shadows. Inline part metadata remains active. Directories, ZIPs and CSLs are supported; an explicit missing or invalid path fails. `doctor.shadow_sources` lists the selected paths. The original library and shadow files are read only.

`part.connection_metadata` and each inspection instance's `connection_metadata` expose coverage, source and record counts, and parsing diagnostics. `complete` means metadata was consumed without reported gaps, including an intentional clear-to-empty result. It does not mean every physical connection has been modeled. `partial` and `none` distinguish weaker evidence; unsupported or invalid commands remain visible. Geometry completeness and connection coverage are separate fields.

## Discover and preview

```sh
./ldraw-agent inspect output/shadow-snap.mpd --limit 20
./ldraw-agent connectors output/shadow-snap.mpd --occurrence 1 --limit 20
./ldraw-agent snap output/shadow-snap.mpd --moving 1 --fixed 0 --limit 5
```

Use the same `--section` and `--colour` selection for all three commands. Occurrence indices identify physical leaves, including embedded DATs; `placement_path` identifies type-1 placement ordinals from root to leaf. Source line paths remain available in inspection reports. `connectors` returns original world-space frames, profiles, stable `feature_id`, source/provenance, native occupancy and observed contacts. `mating_kind` / `mating_source` identify the interpretation used by the adapter described below. Pagination uses `--offset` and `--limit`.

`snap --moving N` searches all stationary leaves; `--fixed M` narrows the search. `--moving-feature ID` and `--fixed-feature ID` select exact connector IDs from `connectors`. Quote IDs as shell arguments. Indices and feature IDs are scoped to the current model/library revision.

Each distinct candidate includes:

- `position` / `matrix`: the selected moving leaf's resulting world pose.
- `delta`: the rigid world transform applied to all `moving_instances`.
- `local_placement`: `ref`, `at`, and `matrix` for the actual part/submodel reference being moved, already converted through the parent inverse.
- Original moving/fixed features, `residual_before`, verified `contact_status`, and a bounded collision report against stationary parts.

By default only the leaf moves. `--moving-depth 0` moves its outermost placement as a rigid submodel; depth 1 moves the next reference along its path, and so on. Choose a leaf containing the intended mating interface. All descendants of the selected ancestor move together, and all are checked against the stationary scene. Existing contacts within that submodel remain occupied. Fixed connectors used by stationary parts are excluded; cross-boundary contacts of the moving object can detach. `--allow-occupied` explicitly permits reuse, for example multiple clips on a long bar, and still runs collision checks.

Reviewed Technic shafts reserve engaged intervals instead of their entire feature. Separate bushes or supports can share an axle when their intervals do not overlap. `--allow-occupied` cannot bypass conflicting occupation of a reviewed hole/span. Read `collision.interface_errors` as well as the ordinary body-overlap report. Thin layers sharing a pin grip must complete its retaining seat; move them as an assembled module when a single layer would leave an incomplete grip.

Candidates are ordered by body-collision status, unresolved overlap count, contact confidence, then leaf translation distance. Free roll is preserved; the search does not enumerate every hinge angle, roll or sliding position. `--max-candidates` defaults to 100 distinct poses to check; `--limit` defaults to five returned candidates. Read `search_truncated`, `candidates_truncated`, `checked_candidates`, and rejection counts. Searches exceeding 100,000 feature pairs fail with a scoping suggestion. `--max-instances` bounds model expansion. No eligible verified candidates returns exit 1; invalid selectors return structured JSON and exit 2.

## Apply to an MPD copy

```sh
./ldraw-agent snap output/shadow-snap.mpd --moving 1 --fixed 0 \
  --moving-depth 0 --candidate 0 --output output/repositioned.mpd
```

The output must differ from the input. `--force` permits replacing an existing output after successful checks. Candidate indices are zero-based within the returned list. The tool refuses a candidate with a detected body overlap, validates the serialized result and checks the complete resulting assembly before writing atomically. General overlap review warnings can remain: read the candidate's collision report and final geometry diagnostics. With `--section`, the output contains the selected dependency closure, including its preview wrapper when `--colour` was supplied.

Editing a nested leaf clones the section ancestors on that occurrence's path as needed, preserving their headers and other placements. Other instances of a shared section keep their original poses. Python `apply_snap(model, report, candidate=0)` returns a copy and rejects reports from another model revision; callers must validate and review that copy before writing it.

## Collision interpretation

Shadow data describes mating interfaces, not complete solid volumes. Inspection uses resolved pyldraw3 geometry for AABBs, a 15-axis separating-axis test for oriented bounds, and curated rectangular brick/plate body envelopes in arbitrary rigid orientations. Submodels expand to physical leaves for all these checks.

| Result | Meaning |
|---|---|
| `rectangular_body_overlap` | Curated body envelopes penetrate beyond 0.5 LDU, which is CAD rounding for `ldraw-mujoco` too. An assembly error; a matching connector never cancels it. |
| `oriented_bounds_separated` | AABB overlap was eliminated by oriented boxes. |
| `stud_zone_overlap_review_connections` | Body envelopes are separate; stud-inclusive bounds overlap. Check reported connection evidence. |
| `review_oriented_bounds` / `review_aabb_only` | Remaining envelope overlap requires material review, particularly for hollow or irregular parts, such as a plate standing at right angles in the underside of another. `review` measures the exact surfaces. |

A snap's aggregate status is `blocked`, `review_required`, or `no_collision_found`. The last means no collision was found by these checks; `physical_validity` remains `not_proven`. General material intersection, containment, legal articulation, insertion clearance, strength and stability still require further review. Internal relationships of a rigidly moved module are unchanged during candidate checks; the CLI checks the full model before writing.

## pyldraw3 1.7 compatibility notes and sources

The [API reference](https://hbmartin.github.io/pyldraw3/api/), [local README](../../pyldraw3-README.md), [LDCad shadow guide](../../LDCad-Shadow-library.pdf), and [LDCad meta reference](../../LDCad-metas.pdf) describe metadata loading, profiles, source precedence, contacts and rigid snapping. The supplied shadow's [license](../../../data/offLibShadow/LICENSE.md) remains with its source files.

The installed version's generic snap solver aligns connector axes, while its strict stud contact check expects opposing axes. LDCad female cylinders point inward; inferred primitive sockets point outward. `connection_adapter.py` adapts temporary query frames for these two calls, retaining the original reported frames and IDs. Regression tests include ordinary and sideways stacking.

The supplied library also describes some brick/slope undersides as closed square cavities of radius 6 LDU. pyldraw3 1.7 classifies longer examples as pin holes and rejects their round-stud pairing. A narrow query-only projection models an inscribed round stud for these sockets, marks it **potential / heuristic** evidence, and retains the original square profile in reports. Other square, axle, pin and generic interfaces keep pyldraw3's compatibility rules. Retest these adaptations when updating the dependency pin; do not interpret complete metadata coverage as complete solver support.

The [parrot SNOT reference](../../../examples/parrot/README.md) also establishes deep round underside sockets in `22885`/`67329` (R 6, length 36) and `47457` (R 6, length 12). The adapter projects these inspected, closed, uncentred sockets to potential stud receptacles without changing the reported metadata. Other part IDs, radii, lengths, open/centred cylinders and flexible profiles are excluded. Recessed sockets can still be omitted by the dependency's whole-box entry-face test; the full parrot retains that warning with explicit interface evidence rather than relaxing generic checks.

## Measured wheel assemblies

The two measured recipes in `ldraw_tools.vehicles.axle()` place tyres and rims
as separate physical leaves. Their official shortcut relationships are:

| Package | Holder / rim / tyre | Actual tyre envelope | Interface |
|---|---|---|---|
| `classic` | 4600 / 4624 / 3641 | Diameter 36, width 16 LDU; track 60 | Co-located rim/tyre from `4624c01`; holder pins at local Y=5, stud body plane Y=0 |
| `touring` | 6157 / 6014b / 6015 | Diameter approximately 50, width 28 LDU; track 92 | Tyre at rim-local Z=-6 from `6014bc01`; holder pins at local Y=5, stud body plane Y=8 |

For the touring package on the road, holder origin Y=-30, wheel axis Y=-25,
holder stud plane Y=-22, and the first plate top Y=-30. A second plate reaches
Y=-38. The fenders used here sit at Y=-62, X=±20 and face outwards. These are
local construction contracts, not guesses from full bounding-box heights.
`vehicle wheels` reports current installed bounds alongside the authored recipe.
Changing the wheel package requires rechecking the complete chassis and body.

