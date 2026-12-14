# Design lint for LDraw Nova

## Development checkpoint

Successful builds run read-only design lint automatically. The standalone command accepts plans, MPDs and LDRs. Its single rule compares pairs of plain rectangular bricks, plates or tiles in the same section and step. On the seven-model corpus it offered 113 well-supported and 339 conditional suggestions and rejected 37 pairs. The current CLI contract defines the four outcomes, including `unassessed` when evidence or budget runs out. The original proposal below predates the implemented connector and support policies. [CLI contract](../agent/reference/cli.md#design-lint) · [Evaluation and reproduction](../reports/design-lint-revised.md)

| Remaining development question | Known limitation and next step |
|---|---|
| Which suggestions do constructors actually use? | A merge can erase an intentional seam or make a section harder to remove. Candidates can share a source part. Record author decisions on visible paving, lift-off sections and hidden chassis joints, then rebuild and review the edits authors choose. |
| When can a conditional suggestion be resolved? | Connector metadata describes occupied sites. Bounding boxes give limited evidence about hollow parts, clearance and motion. Compare additional before/after neighbourhoods with the existing surface interference tool and record disagreements by part and connector. Strength and insertion order still require construction review. |
| Can the replacement be sourced? | The catalogue resolves a part and a colour independently. Manufactured part–colour availability remains unknown. Evaluate a versioned offline inventory before offering an availability claim. |
| How should an intentional seam survive future lint runs? | Justified suppressions and portable annotations remain design proposals. Test narrow per-finding scope, stale fingerprints, MPD round trips and independent validation errors before adding persistence. See [justified suppressions](#justified-suppressions). |
| What should be rechecked on dependency changes? | The indexed path relies on the pinned matcher's pair-local behaviour. Copper Bean took 22.44 s with all 429 candidates and no fallbacks. On dependency changes, repeat the full-scene differential and measure baseline inspection, fallback cost and memory against this baseline. The [attachment and performance evaluation](../reports/design-lint-attachments.md) covers the original construction plan and the current build path. |
| What verification remains open? | The attachment evaluation recorded 858 full-suite passes, the same 78 failures and one skip as at build integration, and one later roll test passing separately. All seven reference comparisons passed. Track the outstanding failures separately and repeat the suite on the revision considered for release. |

## Original assessment

**Recommendation.** Add a read-only `ldraw-agent lint` command with one built-in rule, `design.merge-rectangular`. Suggest replacing **two edge-adjacent, plain rectangular parts in one layer** with one catalogued part of the same family. Give the constructor the exact replacement and the evidence for it. Keep the decision about the seam, the build sequence and whether the part is worth sourcing with the constructor.

This assessment covers repository revision `d59f918c`. The commands, report fields and annotations proposed below are design contracts for a future implementation.

## What Nova already knows

| Question | Existing implementation | Use in the linter |
|---|---|---|
| What did the author place, and where should an agent edit it? | [Plan loader and builder](../../ldraw_tools/builder.py), [identity and source map](../../ldraw_tools/identity.py), [symbol resolution](../../ldraw_tools/catalog.py) | Build a copy of the plan through the existing pipeline. Retain the declaring file, JSON Pointer, section, local step and ID, expanded copy ID, parent path, and the original placement expression. Several copies can point to the same JSON entry. |
| What does an existing MPD contain? | [Document handling](../../ldraw_tools/document.py), [source validation](../../ldraw_tools/validation.py), [occurrence inspection](../../ldraw_tools/connectivity.py) | Parse with pyldraw3. Preserve the definition and its local type-1 transform as well as every reachable occurrence, its composed world transform and effective colour. Stop at embedded physical DAT boundaries. Use section and source lines for navigation. An occurrence index is specific to one expansion. |
| Which rectangular parts fit the footprint? | [Curated body profiles](../../ldraw_tools/data/rectangular-parts.json), [part facts and interfaces](../../ldraw_tools/placement.py), [metadata lookup](../../ldraw_tools/part_metadata.py) | The 36 profile entries give local X/Z stud counts, body height and top-stud flag. Use exact installed references and measured connector frames. Database bounding boxes and category dimension estimates include protrusions. They are useful for discovery but cannot establish a stacking plane or equivalent underside. |
| Does the part exist in this colour? | [Catalogue resolution](../../ldraw_tools/catalog.py) checks installed parts and LDConfig colours independently. The [database reader](../../ldraw_tools/part_metadata.py) also exposes descriptions and extents. | The supplied database has colour definitions and catalogue-number mapping tables. Neither supplies a manufactured part–colour inventory. Track library resolution, manufacture evidence and user inventory separately. |
| Which parts touch or mate? | [Contact adapter](../../ldraw_tools/connection_adapter.py), [inspection and snap proposals](../../ldraw_tools/connectivity.py), [geometry analysis](../../ldraw_tools/geometry.py) | Reuse the curated inspection and adapted contacts, including positions, axes, kinds, roles, feature IDs, status, residual and provenance. The existing snap proposal already checks occupied sites and collision evidence. Lint needs its own many-to-one identity mapping. |
| Which checks protect a proposed edit? | [Shared checked build](../../ldraw_tools/workflow.py), [collision pairs](../../ldraw_tools/collision.py), [mechanism graph](../../ldraw_tools/mechanism.py), [MuJoCo review](../../ldraw_tools/mujoco_review.py) | Reuse assembly validation, oriented-body separation, structural and mechanism contracts where declared. MuJoCo interference/hold and rendered review remain available for an author's subsequently edited model. Geometry reports explicitly qualify physical validity. |

There are close precedents. Appearance warnings identify exposed side studs, obstructed glazing and deep overlaps. Snap reports give a local placement and the reasons some candidates failed. Architectural generators choose standard lengths while laying out a wall or slab, and the wall generator can deliberately break a run to establish a bond. I found no general command or check that inspects a finished construction for a many-to-one replacement, or a persistent per-finding lint suppression. The existing `design` command serves palettes and architectural details. [Appearance checks](../../ldraw_tools/appearance.py) · [Architectural generators](../../ldraw_tools/architecture.py) · [CLI registrations](../../ldraw_tools/cli.py)

### A measured reason to compare individual connections

I ran the checked builder in memory using the installed official library, the repository shadow data and the pinned pyldraw3 1.7.0. All placements used LDraw colour 4. The two `3023b.dat` plates had identity rotations and origins at `[0,-8,-10]` and `[0,-8,10]`. The alternative was one `3022.dat` at `[0,-8,0]`.

| Support | Evidence before and after | Decision |
|---|---|---|
| One `3003.dat` 2×2 brick | Both builds passed. The same four stud centres on the same brick mated. The four original contacts were `potential` through the adapted one-wide underside, the four replacement contacts `confirmed` through the shadow sockets. Both inspections reported complete connector metadata for the parts. | A candidate for the rule. Exact equality of contact status or replacement-side feature IDs would discard the motivating example. |
| Two parallel `3004.dat` 1×2 bricks, each supporting its own plate | Both builds passed and both had four contacts. Nova's optimistic component count changed from **two to one**. The baseline had disconnected-evidence and floating-group warnings. | Reject. The larger plate ties two independently removable assemblies together, even though it preserves all four occupied stud positions. |

Tile undersides also differ in this installation. `3068b.dat` exposes a primitive-derived central receptacle in addition to the four corner seats. The two `3069b.dat` tiles provide different underside features. A centre attachment, a nearby protrusion or access to the old seam can change the decision.

## Rule contract

1. **Establish the baseline.** Inspect the whole root and keep validation diagnostics intact. For plans, use `load_plan` and `build_checked`. For LDR/MPD, validate the original source in the assembly profile and inspect the parsed model. Stop suggesting edits on a baseline with validation errors. Surface warnings and use their coverage implications. A standalone MPD carries only the construction intent encoded in that file. Identify the input kind and which checks ran in the report.
2. **Choose editable pairs.** Index direct physical siblings by owning definition, local building step, family, colour binding, face orientation and layer. Start with an explicit reviewed list of plain bricks, studded plates and smooth tiles, keyed by exact part code and using the existing profiles for dimensions. Exclude, for example, the profiled embossed `98283` and ribbed `91405`, decorated and modified parts, jumpers, shortcuts, embedded replacements and unreviewed mould variants. Review groove/edge finish for tiles. Admit aliases only after an explicit reviewed mapping verifies their geometry and interfaces. Never infer interchangeability from a name.
3. **Match an exact rectangle.** In a common part-local frame, allow equal stud-face normals and relative in-plane quarter turns. Transform both body footprints into integer stud cells relative to a shared datum. Require a full common edge whose union is one rectangle, the same top and bottom planes, and matching surface finish and top stud sites. Test residuals before snapping to grid. Derive a candidate's section-local origin and proper rotation by mapping its own profile onto the union. This works inside a rotated or sideways module. Exclude stacked plates, opposite stud directions, gaps, corner contact and partial overlaps. Index edges so enumeration is local and bounded. Pairwise suggestions can overlap. Report their conflicts and evaluate each against the original baseline.
4. **Preserve colour and availability.** Keep authored inheritance: two local colour-16 parts may produce one colour-16 replacement if every reachable use resolves appropriately. Reject a mix of inherited and fixed colour, even when both currently appear red. Preserve meaningful symbolic palette bindings in plans. Skip unresolved, custom or direct colours in v1. Look up each effective replacement part–colour pair using an optional versioned offline inventory with explicit mappings into LDraw IDs. A supported pair has evidence with provenance. Missing evidence is `unknown`; explicit exclusion, or absence from a declared exhaustive inventory, is `unavailable`. Withhold unavailable replacements. Show unknown manufacture as a condition on an otherwise supported suggestion. A verified-only filter can omit these. Stock quantities, if supplied, must cover all changed instances. A renderable colour or a similar RGB value cannot supply that evidence.
5. **Account for construction intent.** Never combine placements across a section, instance boundary or step. Evaluate an edit to a shared definition in **every** reachable placement, with its own colour, parent and sibling neighbours. Emit one definition-level finding with its affected copies. A section filter selects findings while retaining whole-root context. If any use fails or the full context is missing, withhold the edit. For plans, index inbound ID paths, placement constraints, flex endpoints, mirrors, repeats, anchors and structure/mechanism contracts, including ancestor and included-file references. V1 issues an edit recipe only for independent editable entries whose replacement can preserve these declarations. Skip generated copies, imported assets, dependent seats or affected numeric contracts that cannot be remapped and verified. Do not silently flatten connector-authored design intent into absolute coordinates.
6. **Check a hypothetical replacement.** Construct the real replacement in a private copy. For a plan, rebuild the proposed source edit and rerun declared checks. Compare untouched references, colours and poses by authored identity, since a recompiled snap or numeric selector can move an unrelated part. For MPDs, use a temporary parsed definition and expand from the same root. Do not write a draft or change either input. Check every introduced or changed neighbourhood as described below.

### Graph and collision acceptance

Keep two views of the graph. The first is a contact multigraph. For each old edge leaving the pair, retain the unaffected peer's occurrence identity and feature, role, mating kind, contact position, axis and multiplicity. Map the two old owners to a single candidate owner. Match the multiset against the new edges, one-to-one within documented positional and angular tolerances. Match the replacement side by mating site and compatible interface. Canonicalize co-located alternative descriptions of a single physical site without collapsing distinct occupied sites. Reject a lost site, new engagement, newly shared occupied port, worse residual beyond tolerance, downgraded evidence or an ambiguous match. Check peer-to-peer edges remain unchanged. Preserve provenance of both observations.

For ordinary seated studs, allow the specific one-wide heuristic-to-shadow transition in the measured example after checking the exact stud grid, opposing axes, depth and fit against a reviewed family case. Record the status change. Unexplained potential contacts or incomplete metadata in the affected neighbourhood withhold the suggestion. The reported `complete` flag on geometry alone cannot establish connector coverage. Work with the underlying inspection, since `analyze_geometry` paginates evidence and its automatic contact mode skips assemblies above 500 occurrences.

The second view is rigidity and separation. **Before contracting anything**, require the source pieces to belong to the same rigid assembly. For the first release, require both to engage the same unchanged rigid support directly at ordinary stud seats, on the same side, by the end of their step. This intentionally misses some good substitutions and prevents the split-support false positive. Check that the component partition on unaffected parts and any known motion groups, pivots or detachable interfaces are preserved. A common connected component through a hinge is insufficient. Skip declared moving/removable boundaries and ambiguous interfaces. The source schema does not describe every removable group. A seam between independently lifted covers, an intentionally staggered bond, tool access, load paths and clutch under load may require the constructor's judgment even after these tests. Every finding should say which seam disappears.

Run the existing AABB sweep and oriented body SAT against the hypothetical occurrence in every parent context. Reject positive body penetration independently of mating evidence. Accept an expected rectangular stud-zone overlap only when the involved sites and depth explain it. Withhold on an unresolved overlapping envelope, a protrusion near a changed underside or an unverified unusual engagement. Equal outer boxes cannot clear internal tubes, ribs or hooks. Geometry alone says little about disassembly order or swept motion. Record the extent of collision and connectivity checks explicitly. [Collision statuses](../../ldraw_tools/collision.py) · [Validation limits](../agent/reference/validation.md)

## Command and diagnostic contract

The proposed CLI would support these invocations.

```sh
./ldraw-agent lint --list-rules
./ldraw-agent lint deck.plan.json --rule design.merge-rectangular --report deck.lint.json
./ldraw-agent lint ship.mpd --section deck.ldr --show-suppressed
./ldraw-agent lint deck.plan.json --inventory stock.json --verified-colours-only --fail-on-findings
```

Keep a small static registry of rule IDs, semantic revisions, descriptions and required evidence. Give each rule a read-only analysis context and have it return candidate findings. The driver owns input loading, a shared baseline inspection, deterministic candidate budgets, hypothetical checks, suppression matching and output. A second rule should register alongside the first without editing the build, validator or geometry algorithms. Avoid network lookups, AI calls, automatic plug-in discovery and automatic fixes. Build and review keep their present entry points, default output and exit policy.

Follow Nova's summary/JSON conventions. Ordinary findings exit **0**. Validation failures exit **1** regardless of suppressions. The opt-in CI flag also returns **1** for active findings. Input, dependency, execution or exceeded analysis-budget failures return **2**, with a partial report when available. Distinguish rules completed over their supported domain from unsupported inputs, missing evidence and truncated analysis. Include rule-specific skip counts and reasons. Sort by normalized definition, canonical member identities, rule and replacement. Record candidate and output truncation separately. Keep pagination and suppression display independent of CI counts. Permit an explicit report path only if it cannot alias any input or dependency, including via symlinks or hard links.

An agent needs an edit it can locate, not just a count. For the shared-support example, a summary could read:

> **design.merge-rectangular** · deck.ldr, step 2 · Replace red `front` and `rear` (two `3023b.dat`) with one red `3022.dat` at `[0,-8,0]`, identity rotation. Saves one plate and removes the seam at local Z = 0. Four occupied studs on `support` are preserved. Verify part availability in colour 4.

Use the existing diagnostic `code`, `message` and placement-location conventions. Put these records in `findings`, separate from `validation.diagnostics`. A full finding should carry the following fields.

- Rule/revision, severity `suggestion`, finding fingerprint, status, and explicit preconditions such as `availability: unknown`.
- Source file, definition, local step, both IDs and JSON Pointers, or MPD type-1 lines and semantic selectors. Include affected instance paths, count, and conflicting alternative finding IDs.
- A declarative edit recipe with both source entries, the retained or new ID, insertion step and position, replacement ref, local `at`/matrix or preserved placement expression, authored colour, resolved colours, and physical BOM delta across all copies. For the example, retain `front` at its original list position and remove `rear`. V1 skips candidates with unresolved dependants.
- Before/after occupied peer sites, support and component results, collision coverage, availability source, known surface changes, and any plan-only checks unavailable on MPD input. A constructor accepting the suggestion can rebuild and review the edited plan using Nova's ordinary commands.

For example, the actionable portion of the measured plan finding could be expressed as follows. All coordinates are in the owning section's frame and the JSON Pointers address the original document.

```json
{
  "code": "design.merge-rectangular",
  "severity": "suggestion",
  "section": "deck.ldr",
  "placements": [
    {"id": "front", "pointer": "/sections/0/steps/1/0"},
    {"id": "rear", "pointer": "/sections/0/steps/1/1"}
  ],
  "suggestion": {
    "replace_ids": ["front", "rear"],
    "insert_at_id": "front",
    "placement": {"id": "front", "ref": "3022.dat", "colour": 4, "at": [0, -8, 0]},
    "physical_parts_delta": -1
  },
  "evidence": {
    "support_id": "support",
    "preserved_stud_sites": 4,
    "lost_sites": 0,
    "new_engagements": 0,
    "manufactured_in_colour": "unknown"
  }
}
```

Fingerprint the inspected input separately from the finding. Capture rule configuration, library/shadow and inventory revisions for reproducibility. Cache part facts by their actual library and shadow inputs. Stable sorting, canonical numeric forms and deterministic work limits should give identical findings under the same evidence.

## Justified suppressions

Use clang-tidy's idea of a named check at the site of intentional construction. A Nova finding spans multiple placements and can affect many instances of a shared definition. Use one explicit decision per **rule, definition, exact member set, replacement and context**. Require a nonblank single-line reason. Omit file-wide exemptions, globs, line ranges and next-line semantics. [Clang-tidy suppression semantics](https://clang.llvm.org/extra/clang-tidy/#suppressing-undesired-diagnostics)

**Plan representation.** Propose an optional section-level `lint_suppressions` array with a closed schema. An illustrative entry is below. `<digest>` stands for the full SHA-256 supplied by a real finding.

```json
{
  "lint_suppressions": [
    {
      "rule": "design.merge-rectangular",
      "revision": 1,
      "members": ["front", "rear"],
      "fingerprint": "sha256:<digest>",
      "reason": "The centre seam marks the two access panels on the original deck."
    }
  ]
}
```

The declaring section owns the decision, including for included plans. The finding supplies a ready-to-copy record. Never derive an exemption from free-form `purpose` or existing builder comments. Today's [plan schema](../../ldraw_tools/data/plan.schema.json) rejects unknown keys. Accepting this optional field requires an additive schema change. Old plans should serialize byte-for-byte as before; old Nova versions will reject an annotated inline plan. For teams requiring old-reader compatibility, the same entries can instead live in a companion lint file keyed by owning plan and section. Support that alternative only if old-reader compatibility is required.

**Matching and invalidation.** Define a versioned canonical UTF-8 encoding and hash the normalized rule/revision, owning definition, member and candidate refs, authored colours, local transforms, step membership, replacement, and sorted relevant evidence from every affected use. Include effective colour bindings, support/contact endpoints, nearby collision geometry and relevant dependency, group and availability evidence. For plans, bind the member IDs and pertinent source expressions/contracts as well. Use semantic selectors for occurrences and normalized serialized numbers at the writer's precision. Require unique resolution. Exclude raw line numbers, JSON array offsets, whole-file hashes, dates and the explanation itself. This lets unrelated comments or remote edits survive while moves, recolours, a new contacting neighbour, reuse in another parent or a materially changed rule invalidate the decision. Retain a separate source hash for report provenance.

Resolve suppressions only **after** rules and validators run. Expose active, matched/suppressed, stale, malformed, duplicate/ambiguous, unknown-rule and unevaluated records with source and reason. A disabled rule or budget-limited run cannot establish staleness. A stale record suppresses nothing. Never refresh its fingerprint on load or export. A constructor reviews and renews it. Report counts and audit records even when the concise text hides matched findings. Only a registered design finding is eligible. A record targeting `assembly.body_overlap`, a validation warning, or a structure/hold failure has no effect on that diagnostic, its severity or its exit status. If malformed inline lint metadata prevents schema loading, preserve that input error and validate a private projection with only the optional lint field removed, so the lint report can also show independent construction errors. Keep the ordinary validator's schema-failure behavior.

**LDraw representation.** Export one versioned, single-line JSON payload in an ordinary `0 // NOVA-LINT 1 {...}` comment inside the owning FILE block after its headers, clear of `BFC INVERTNEXT` and its following type-1 record. Use the same placement scope, reason and rule revision. Encode the members as unique local selectors (raw ref, colour token, local pose and step) and include a fingerprint of the **portable** evidence. A plain LDR uses the same convention in its sole section. Raw type-1 lines carry no plan IDs. The human-readable `0 // id: purpose` comments emitted today are not an identity protocol. For ambiguous selectors fail open to the finding. Place bounds on field lengths and record counts, parse JSON as data, and ignore ordinary comments. Model viewers can ignore these records entirely. I checked that a sample prefixed JSON comment survived Nova validation and a pyldraw3 MPD parse/serialize round trip. Third-party editors may discard comments on save; keep the plan as the durable authoring source. [LDraw comment syntax](https://library.ldraw.org/documentation/ldraw-file-format/ldraw-file-format-specification) · [Nova serializer](../../ldraw_tools/builder.py)

Keep **two bindings** where necessary. The plan binding includes authoring information absent from LDraw. The exported binding covers the construction actually observable in that MPD. Have the reporting/export path calculate both from the same checked construction. Export a portable suppression only after the stored plan binding matches afresh and the portable rule independently yields that finding. On standalone MPDs verify the portable binding from the actual source. A record copied to another FILE, an ambiguous copy or a changed context cannot hide a new finding. If evidence required for a binding cannot be recovered, report it as unevaluated.

**Compatibility decision.** Keep ordinary build serialization unchanged, including for plans with lint metadata. Provide a separate, explicit annotation export to a new MPD for constructors who want portable suppressions. This operation belongs outside the read-only `lint` command. Preserve original headers, attribution, non-lint comments, STEP boundaries and all type-1 records. Validate the exported bytes and compare occurrences, transforms, colours and BOM with the source. Comments change byte hashes. Existing external structure contracts can bind to the serialized model hash, and review bundles bind to exact bytes. Never strip comments in those checks or refresh a contract on the user's behalf. Decline an incompatible annotated export and retain the plan suppression. A fresh review belongs to the new bytes. [Revision-bound structure checks](../../ldraw_tools/technic_review.py) · [Review workflow](../../ldraw_tools/workflow.py)

## Testing and rollout

| Test family | Positive case | Negative or mutation case |
|---|---|---|
| Geometry and parts | Side-by-side 1×2 plates on a common 2×2 support, end-to-end bricks, matching grooved tiles, a rotated nested module | Missing target ref, masonry/printed/jumper/ribbed part, plate plus tile, stack, gap just beyond tolerance, L-shape, misaligned plane, reflected transform, embedded part with a similar name |
| Connections and material clearance | All old peer sites preserved across a change of part-local feature IDs and the reviewed evidence upgrade | Four contacts but two assemblies become one; same peer/count but one site shifts; an extra centre socket engages; one site loses support; ambiguous or degraded match; nearby geometry intrudes into a new underside tube |
| Structure and source semantics | Two independent placements in the same step; one shared definition verified in two rotated copies | Independent lift-off covers, hinge-spanning bridge, cross-step seam, corner of a removable floor, checked child that collides only in one parent, partial repeat, mirror, dependent `on` path or stale numeric contract |
| Colours and coverage | Two inherited placements in a definition reused in two verified colours; report both | Fixed vs inherited red, original colour transition, unsupported colour in the second use, unknown vs unavailable inventory, missing shadow, budget exhausted before the last instance |
| Suppression lifecycle | Justified decision survives a rebuild, unrelated comment/line shifts, finalization and an annotated MPD round trip | Move/recolour a member, reuse the same ID with another ref, change a neighbour/step/rule/replacement, copy the annotation across FILE, strip comments, duplicate a selector, use a whitespace reason, target a validator, add a genuine body collision while the suppression exists |
| CLI invariants | Identical canonical findings on repeated runs; active findings return 0 by default; optional CI flag returns 1 | Suppressed finding cannot alter validation output; input and includes remain byte-identical; report destination aliases an input; unannotated build/review outputs and existing exit codes regress; truncated output hides an active CI finding |

Start with fixtures built on [existing synthetic shadow and real-library connectivity tests](../../tests/test_connectivity.py), [plan identity/contract tests](../../tests/test_authoring.py) and [validation tests](../../tests/test_validation.py). Inject exact positive/negative contact differences into small graphs as well as exercising full plans and MPDs. Pin evidence versions in integration tests. Compare counts, transforms, graph witnesses and source locations. Test malformed lint annotations alongside invalid construction so a lint parser cannot mask source validation. Compare legacy build bytes and review outcomes on untouched inputs. For an export, also check an independent CAD import/BOM and the finalizer; the observed parser round trip covers only Nova.

Implement in three increments: baseline inspection and a read-only pair rule with the two measured fixtures; actionable source recipes, whole-root checks and availability reporting; then suppression persistence, audit and export compatibility. Before enabling the rule for authors, sample accepted, rejected and skipped pairs on existing models, including modular floors and intentionally bonded walls. Record actionable findings, false positives, missed known opportunities, coverage and runtime. In the [repository benchmark](../../bench/README.md), compare optional lint-assisted authoring against the unchanged workflow on frozen briefs. Judge accepted edits by retained validation/hold results, visual intent and author decisions as well as part count. Lower part count alone is an inadequate acceptance criterion.
