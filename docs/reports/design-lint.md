# Rectangular merge lint, first increment

The measurements here describe the first implementation. See the [revised rule and evaluation](design-lint-revised.md) for the current behaviour and the [performance report](design-lint-performance.md) for the introduction of the indexed evaluator.

Run the optional command on an authored plan to get edit locations in the declaring JSON files. An LDR or MPD gives locations in the supplied LDraw source.

```sh
./ldraw-agent lint examples/building-fittings/porch/scene.plan.json
./ldraw-agent lint examples/copper-bean/copper-bean.mpd --max-candidates 25 --report copper-bean.lint.json
```

The command prints JSON. An optional report destination must be a **new file**. This initial evaluation predates [automatic lint after successful builds](design-lint-build.md). Lint uses Nova's existing library and build caches, withholds file-backed CLI telemetry, and never saves a hypothetical assembly. Exit 0 means the baseline passed the selected assembly checks, including when there are findings or coverage limits. Exit 1 indicates baseline validation errors. Nova's ordinary input, authoring, dependency and I/O errors return 2. A source error remains visible in the report. Lint makes no network or AI calls.

## Reading the result

- **Accepted** means the proposed two-to-one edit met the rule's structural and geometric evidence requirements. Each row gives the two original source locations, the exact new placement in the owning section's coordinate frame, effective colours and the number of affected copies. For a plan, retain the first ID and position in the step, review any purpose text, and remove the second entry. For LDraw, replace the first indicated type-1 record and remove the second. Review the lost seam and rebuild after any chosen edit.
- **Rejected** means there is affirmative evidence against the edit, such as a changed colour binding, a step boundary, a newly joined component, a changed occupied site or a penetrating body. **Unassessed** means the evidence or source-edit support is insufficient, or the assessment budget was reached. Read the machine-readable reason. A finding records the first decisive reason. Later tests on that pair may consequently have no evidence.
- `candidates` lists individual decisions. `counts` and `reasons` cover all enumerated proposals. `skipped_adjacencies.no_reviewed_rectangle` counts same-family full-edge matches whose union has no admitted target shape. `eligible_occurrences` counts occurrences of admitted plain parts. Other families and boundaries that are never enumerated cannot appear as zero-risk decisions.
- `evidence` uses zero-based placement paths through the root's type-1 records to distinguish installed copies. Steps and MPD source lines are one-based. Matrices and translations in `replacement` are section-local, while contact positions in `sites` are world LDU. Each site identifies its unchanged peer and feature. `potential` and `confirmed` are the matcher's evidence grades. A reported collision witness includes the broad-phase status and peer path.
- The report declares `part_colour_availability: unknown` and `physical_validity: not_proven`. Availability applies to every proposal. An installed geometry file and an installed palette code establish neither manufacture in that colour nor stock. Each suggestion is evaluated independently against the original. Two rows sharing a source placement are alternatives.
- This evaluation used the original default of 100. Current builds and standalone lint assess all candidates by default. Cheap step, colour and authoring exclusions precede the budget. Each remaining pair consumes one slot, including pairs that fail the first support check. Over-budget pairs remain in the report under `assessment_budget`. Read `budget_exhausted` before interpreting a model-wide count.

## How the rule decides

The rule reuses Nova's checked plan builder, assembly validator, source map, curated contact adapter, connected components, physical document overlay and collision checks. A small explicit list admits 34 plain brick, plate and tile codes from the existing rectangular profiles. The embossed masonry brick and ribbed plate are outside the list. Candidate pairs must share an entire edge, be coplanar, have the same stud-face orientation and form a rectangle present in the list. The edge index uses section-local endpoints rounded to four decimal places in LDU; borderline coordinates can miss a match. In-plane quarter turns and sideways assemblies are supported. [Implementation](../../ldraw_tools/design_lint.py) · [Body profiles](../../ldraw_tools/data/rectangular-parts.json)

For a standalone LDR, Nova checks the original source first. If the sole error concerns MPD delivery packaging, lint repeats assembly validation using Nova's virtual FILE block and original-line mapping. ROTSTEP instruction boundaries count alongside STEP. Known LDCad/LeoCAD group directives, MLCAD BTG and LPub instructions in an affected section or ancestor leave the edit unassessed.

A definition produces one decision for all its reachable occurrences. The rule compares direct siblings, protects local building steps and colour inheritance, and expands every use from the root with its actual transform and effective colour. It requires a shared, unchanged ordinary stud support inside that occurrence of the section, present by that step. Two separately supported pieces in different observed components would bridge those components if merged. A missing shared support in an otherwise connected model leaves the pair unassessed.

The hypothetical inspection expands the actual replacement part in each world pose. All unaffected peers retain their original identities and poses. Matching compares the *occupied sites* on those peers, including feature identity, role, centre and axis on the expected lattice. Four contacts at different sites would change the decision. Replacing a heuristic square-underside seat with a confirmed seat can pass; an unexplained potential match, ambiguous occupancy or weaker evidence withholds the edit. The trial also checks rectangular body penetration and unresolved envelope overlaps against parent and sibling geometry. A matching contact cannot waive a body collision.

The current rule deliberately misses replacements. It withholds partial repeats, mirrored plans, imported/generated definitions and edits in contexts with unresolved placement dependencies or structure/mechanism contracts. It preserves inherited vs explicit colour and symbolic palette intent for accepted plan edits. A standalone MPD has no access to the plan's contracts. The rule looks for two parts in one layer; fitting three plates, a stack or an unlisted mould variant requires another analysis. It cannot infer intentional removable seams, prove load-bearing strength, predict assembly order, or establish clearance throughout motion. Whole-scene contact inspection and collision sweeps can dominate elapsed time. The candidate limit does not bound baseline validation.

## Repository experiment

Each row is one fresh CLI process, timed from launch through JSON output. The processes used the installed official library, repository shadow data, a warm library index, pyldraw3 1.7.0 and CPython 3.14.4. The source file's SHA-256 was checked before and after each run. All seven baselines passed Nova's assembly checks. The Copper Bean run used a budget of 25; the other runs used 100. Counts refer to definition-level proposals.

| Input | Physical occurrences | Accepted | Rejected | Unassessed | Wall seconds |
|---|---:|---:|---:|---:|---:|
| [Porch plan](../../examples/building-fittings/porch/scene.plan.json) | 36 | 6 | 4 | 0 | 1.20 |
| [Battlement plan](../../examples/building-fittings/battlement/scene.plan.json) | 25 | 0 | 0 | 1 | 1.09 |
| [Market stall plan](../../examples/archive/building-atlas/details/market-stall/scene.plan.json) | 33 | 1 | 5 | 2 | 1.15 |
| [Boarding stairs MPD](../../examples/7893-boarding-stairs/7893-boarding-stairs.mpd) | 21 | 0 | 0 | 0 | 1.74 |
| [Pickup plan](../../examples/archive/vehicle-atlas/pickup/scene.plan.json) | 129 | 2 | 0 | 24 | 4.26 |
| [Boombox plan](../../examples/boombox/boombox.plan.json) | 392 | 0 | 6 | 9 | 14.88 |
| [Copper Bean MPD](../../examples/copper-bean/copper-bean.mpd) | 1,022 | 9 | 0 | 420 | 101.59 |

**Porch.** Replacing dark-bluish-grey tiles `p0029` and `p0030` with `87079.dat` at `[-40,-168,-20]` preserved eight sites on `p0027`. The adjacent pair `p0030` and `p0031` is an alternative, so the six accepted rows cannot be added up as six parts saved. Across the two rows of tiles, four proposed merges would join previously separate components.

**Market stall and pickup.** The stall's `p0027` and `p0028` can become one `3001.dat` with 16 preserved external sites. Five other stall pairs cross colour boundaries. On the pickup, the proposed plate merge for `pickup-chassis.ldr` placements `p0009` and `p0010` preserves 32 sites. Twelve pickup pairs lack a shared support below, eleven involve an unverified mating site, and one cabin pair has a support outside its section or step. Foundation plates held together from above are a plausible missed opportunity for a future rule revision. The evidence here does not establish that each withheld edit is desirable.

**Boombox.** The pair `tuner-scale-9-low` and `tuner-scale-10-low` preserved all eight occupied sites in the trial, but a nearby envelope remained unexplained. Its peer path is `[166,26,0]`. Six other candidates span building steps. Seventy-seven additional edge matches lacked an admitted rectangle. This is a count of the limited catalogue's coverage, not 77 verified opportunities.

**Battlement and boarding stairs.** The two battlement bricks `p0011` and `p0024` qualify geometrically but lack shared support. Only two of the boarding stairs' 21 occurrences are on the plain-part list and they yield no eligible pair. These examples distinguish an examined candidate with insufficient support evidence from an empty search.

**Copper Bean.** Of 429 candidate pairs, 25 entered assessment, 16 encountered an unverified mating site and nine were accepted. The remaining 404 have individual budget records. The baseline uses all 1,022 occurrences to retain contacts across section boundaries. At this scale wall time reached 102 seconds even with the reduced candidate budget. The nine accepted findings describe the assessed prefix only.

## Regression checks

The [lint tests](../../tests/test_design_lint.py) exercise all three families, rotated local frames, gaps and overlap, the shared and split supports, nested copies with different effective colours, source pointers and MPD lines, missing metadata, missing replacement geometry, changed contact evidence, construction boundaries, budgets and input immutability. A second-copy obstruction test places a round plate next to just one instance of a tiled module. The common edit is withheld for both copies.

The measured two-plate case retains the same four support studs, from four potential contacts before replacement to four confirmed contacts afterwards. Splitting the supporting brick into two separately supported strips keeps the contact count at four but causes the candidate to be rejected. These fixtures guard against both a contact-count-only comparison and a requirement for byte-identical connector evidence. The [design assessment](../plans/design-linter.md) describes the longer-term proposal.

The focused lint, CLI-reference, validation, workflow and report suites passed 74 tests, including 19 lint cases. A separate selection of existing connectivity and authoring tests produced the same ten failures and 35 passes on this branch and on the unchanged `d59f918c` baseline with the same installed library. The failures include the 3705/32064 snap candidate and named Technic/flex fixtures. These results cover the selected suites; the full repository suite was outside this run.
