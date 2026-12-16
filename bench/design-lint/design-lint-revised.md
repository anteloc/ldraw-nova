# Rectangular merge suggestions after the policy revision

The revised rule offers **452 suggestions from 489 candidates**. Of these, **113** have well-supported connector and collision evidence and **339** need further review. The previous version offered 139 suggestions. All 15 previous rejections remain rejected. The revised rule also identifies 22 proposals that would join separate assemblies within a construction step or installed section. The [candidate ledger](design-lint-revised-candidates.csv) gives the old and new decisions, caveats, replacement and source locations for every pair.

## How to read a suggestion

An `accepted` result means the changed parts preserve their confirmed occupied interfaces and pass the scoped assembly and collision comparisons. A `conditional` result also preserves the measured interfaces, with specific evidence to review. A `rejected` result identifies a conflict. An `unassessed` result explains missing evidence, unsupported source semantics, new unresolved overlap or an exhausted budget. Candidates are independent alternatives. More than one suggestion can involve the same source placement.

**Occupied sites.** In each installed copy, the rule matches the stationary occurrence and feature ID. It compares both endpoints’ world positions, directed axes, roles and kinds across moulds. Rotation around an ordinary circular stud’s own axis is immaterial. A lost, gained or displaced engagement rejects the proposal, even when the total count is constant. A new duplicate connector claim also rejects it. A preserved claim that already competes with another part carries a caveat. Incomplete connector coverage, ambiguous original occupation or contact between edited members can leave an edit unassessed. The comparison uses the native matcher’s actual sites on the original neighbours, including baseplates, window frames and decorative parts. Only the two edited parts and their proposed replacement need to be admitted plain rectangles.

A potential contact or a drop in confidence or grade makes the suggestion conditional. The endpoint records give the part-local feature ID, source, confidence and world pose so the constructor can inspect the difference. Native connector matching can miss a physical connection or report a misleading one. Geometrically equivalent evidence does not establish clutch, legal motion or load capacity. [Rule implementation](../../ldraw_tools/design_lint.py)

**Construction boundaries.** The original global component must contain both members. The pair must also be connected among direct placements in their installed section by the end of their build step. This second check is a component lookup on existing ordinary stud/socket edges. A connection from above or sideways suffices, as do several different carriers. The rule assigns no weight or minimum number of studs to an edge. A connection supplied exclusively by a different section, a later step or an articulating interface cannot establish membership. The JSON names this decision `separate_assemblies_at_build_step`.

Source and grouping checks still protect authored step and colour bindings, declared mechanisms and structures, known grouping directives and dependent placements. The rule expands every installed copy of a modified definition in one hypothetical overlay. Unchanged-to-unchanged contacts stay fixed in the indexed matcher. Given identical external sites, contracting two members already in the same component preserves connectivity among surviving parts. Intentional separation, removable details and articulation within an opaque catalogue part may have no representation in the file. [Scene index](../../ldraw_tools/lint_scene.py)

**Collisions.** Nova’s existing collision routine measures both the trial and the original pair against the same installed neighbour. Original results are cached per occurrence pair for the duration of a lint run. A new curated rectangular-body penetration rejects the merge. A pre-existing body overlap whose change cannot be localized, or a new or increased unresolved envelope, leaves it unassessed. A separated pair contributes no collision finding. A rectangular stud-zone overlap with a preserved peer contact uses the usual connector evidence.

For other overlaps to qualify for a conditional suggestion, the collision classification must already exist against an original member. The applicable oriented or body depth must not increase, and the trial’s intersecting world-axis bounding box must fit within the union of qualifying original intersections, within Nova’s collision tolerance. All combinations of original members are considered when both endpoints are edited copies. Comparing footprint as well as depth catches a replacement entering a new area at the same penetration depth. The comparison uses existing bounds and witnesses. Material inside a hollow, grooved or irregular part can change while all of these measurements stay equal. [Collision evidence](../../ldraw_tools/collision.py)

## Seven-model evaluation

Each input used the same original bytes, library, shadow data and unexhausted candidate budget. The definition-level source placements and proposed changes match the earlier evaluation for all 489 rows. Every inspected source’s SHA-256 matched the committed model after the run. [Previous investigation and evidence](design-lint-policy.md)

| Model | Candidates | Previous suggestions | Well-supported | Conditional | Rejected |
|---|---:|---:|---:|---:|---:|
| Porch | 10 | 6 | 6 | 0 | 4 |
| Battlement | 1 | 0 | 0 | 1 | 0 |
| Market stall | 8 | 1 | 1 | 2 | 5 |
| Boarding stairs | 0 | 0 | 0 | 0 | 0 |
| Pickup | 26 | 2 | 5 | 9 | 12 |
| Boombox | 15 | 0 | 0 | 9 | 6 |
| Copper Bean | 429 | 130 | 101 | 318 | 10 |
| **Total** | **489** | **139** | **113** | **339** | **37** |

Across the corpus, 11 previously unassessed cases became well-supported suggestions and 302 became conditional suggestions. Of the original 139 suggestions, 102 remain well-supported and 37 now explicitly flag potential seats. No corpus candidate remained unassessed. Among conditional suggestions, 315 have potential sites, 281 have pre-existing unresolved envelopes and 29 have weaker connector evidence. These caveats overlap.

On Copper Bean, **266 of the 276** former `unverified_mating_site` cases now yield conditional suggestions. The other ten require a connection outside the section or step-local assembly. The **18** former `no_shared_stud_support` cases yield eight well-supported and ten conditional suggestions. None needs a shared immediate support.

### Representative decisions

| Candidate | Decision and interpretation |
|---|---|
| Pickup **#24**, chassis p0010 + p0011 | Two black 3795 plates → 3032 under the body. All 32 confirmed sites survive. The hidden seam and same-section connection make this a plausible simplification. |
| Market stall **#1**, p0001 + p0002 | Two foundation plates connect exclusively through pieces above. All 12 sites survive, four with potential grade. Offered conditionally. |
| Copper Bean **#1**, MPD lines 1010 + 1012 | Two 3010 bricks → 3008. All 16 sites survive, eight going from confirmed to potential. Two window neighbours have pre-existing unresolved envelopes. Both caveats and the affected endpoints are visible. |
| Copper Bean **#166**, lines 18 + 20 | Two 3070b tiles → 3069b on a 3811 baseplate. Both occupied studs survive. The old and new envelopes have the same measured depth of 4 LDU. Conditional on the heuristic seats and clearance review. |
| Copper Bean **#392**, lines 423 + 429 | Two tiles → 87079 on separate underlying plates. All eight sites are confirmed, with no collision veto. The larger tile visibly interrupts the paving pattern. A well-supported mechanical suggestion can still be aesthetically undesirable. |
| Copper Bean **#163** and **#164**, bench lines 1940 + 1942 and 1944 + 1946 | Each proposal mutates a definition installed three times. All three copies preserve the seats. Each reports its own envelope witness and occupied peer paths. |
| Porch **#4**, p0029 + p0033 | All eight confirmed engagements would survive, but the larger tile would join two previously independent components. Rejected. |
| Pickup **#21**, cabin p0041 + p0042 | The two tiles connect through the body outside the cabin. Rejected even though the completed vehicle is globally connected. The five market-stall colour splits and six boombox build-step splits also remain rejected. |

The mesh views show the paving joint, the two halves of the porch, and the pickup’s hidden chassis joint in their installed context. [Copper Bean before and after](design-lint-policy-copper.webp) · [Support and boundary examples](design-lint-policy-support.webp)

### Independent material review

We ran the existing `ldraw-mujoco interference` tool on temporary before/after assemblies containing the edited parts, their actual contact peers and envelope witnesses for Copper Bean **#1** and **#166**. In the window case the tool examined six candidate pairs before and five after. In the baseplate case it examined two before and one after. It reported **zero** penetrating pairs above 0.5 LDU in all four files, using surface samples about 1 LDU apart. These samples cover those installed neighbourhoods only. Winding inconsistencies and shallow or unsampled interference limit the conclusion.

Nova already exposes this material check via `review PLAN --no-render`. The constructor can run it on a separately edited design, followed by ordinary validation. Lint neither invokes the external tool nor writes a proposed model. Part–colour availability remains unknown. [Review integration](../../ldraw_tools/mujoco_review.py)

## Performance and verification


The indexed path reuses the fully validated baseline. Section/step components, feature claimants and original collision-pair results are shared across candidates. Every replacement uses the existing local spatial queries for new contacts and collision candidates. The full-scene fallback also checks that no engagement between two stationary parts was displaced. This guards against matchers that resolve competing claims globally. It adds no whole-scene pass to the indexed path.

On Copper Bean the revised indexed run took **22.44 s** for all 429 proposals, compared with **17.07 s** under the previous policy. Candidate assessment rose from 2.18 s to 8.00 s because the rule now evaluates replacements that the previous policy discarded before a trial. Both runs performed the same 8,008 baseline occurrence-pair evaluations. The revised trials made 6,389 local pair evaluations. All seven indexed runs recorded zero full-scene fallbacks. Corpus totals were 35.31 s before and 42.04 s after.

The table shows previous → revised. Each cell comes from one fresh-process benchmark per revision and input, with alternating order, identical input paths, budget 10,000, the same warm library cache, CPython 3.14 and one OpenBLAS thread. The previous evaluator files were taken from `cc88ddbd`. Timing includes library acquisition and JSON serialization. Peak RSS includes those allocations. Machine load affects wall times. Pair counts give a repeatable comparison.

| Model | Total s | Validation s | Candidate s | Trial occurrence pairs | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|
| Porch | 1.37 → 1.31 | 0.27 → 0.23 | 0.09 → 0.11 | 49 → 75 | 111.3 → 111.5 |
| Battlement | 1.24 → 1.54 | 0.33 → 0.45 | 0.00 → 0.05 | 0 → 6 | 111.3 → 111.5 |
| Market stall | 1.50 → 1.70 | 0.42 → 0.45 | 0.07 → 0.24 | 19 → 43 | 111.2 → 111.5 |
| Boarding stairs | 2.09 → 2.17 | 1.28 → 1.27 | 0.00 → 0.00 | 0 → 0 | 111.4 → 111.4 |
| Pickup | 3.51 → 4.22 | 2.24 → 2.05 | 0.22 → 1.09 | 45 → 687 | 160.3 → 164.4 |
| Boombox | 8.53 → 8.67 | 7.33 → 7.16 | 0.09 → 0.32 | 32 → 227 | 148.8 → 150.3 |
| Copper Bean | 17.07 → 22.44 | 13.80 → 13.21 | 2.18 → 8.00 | 2,299 → 6,389 | 187.3 → 208.6 |

**Differential verification covered all 489 candidates.** For the six smaller inputs, the full and indexed reports agreed, including source locations and exclusions. On Copper Bean the full-scene reference inspected the original model and ran all 429 hypothetical overlays, distributing independent trials to eight workers. Their decisions, reasons, ordered contacts, confidence, collision witnesses and installed paths agreed with the indexed evidence. A second full-scene replay checked the final endpoint layout and stationary-site safeguard. That replay reused native pair results only for identical unchanged objects and tolerance arguments. It reran the native broad phase on every complete overlay and recomputed every pair involving a replacement.

**Regression results.** The full suite on the rule-change commit `571e012f` produced **844 passed, 79 failed and one skipped** using CPython 3.12. All 910 pre-existing test IDs had identical outcomes to the historical run on the indexed evaluator, including the same 79 failures and skip. All 14 new cases in that suite passed. The final stationary-contact fallback change passed the 39 focused rule and synthetic differential cases, including a simulated globally displaced engagement, together with the separate repository differentials above. Cases cover positive and negative geometric changes, confidence loss, a rotated bridge from above, a later-step bridge, independent components, nested copies, a second-copy collision witness, occupied-site competition and an increased footprint at the same overlap depth.

To reproduce the comparison for one model, run each mode in a fresh process with Nova’s environment and library configured. Use new paths for the JSON reports.

```sh
export OPENBLAS_NUM_THREADS=1
python -m bench.design_lint examples/copper-bean/copper-bean.mpd --max-candidates 10000 --report /tmp/copper-indexed.json
python -m bench.design_lint examples/copper-bean/copper-bean.mpd --max-candidates 10000 --reference --report /tmp/copper-reference.json
cmp /tmp/copper-indexed.json /tmp/copper-reference.json
```

To regenerate the candidate ledger, use a fresh report directory and the seven input paths in the archived study order. Run from the repository root with Nova's Python environment active.

```sh
export OPENBLAS_NUM_THREADS=1
reports=$(mktemp -d)
python - "$reports" <<'PYTHON'
import gzip, json, subprocess, sys
from pathlib import Path

with gzip.open('bench/design-lint/design-lint-policy-evidence.json.gz', 'rt') as source:
    models = json.load(source)['models']
for i, model in enumerate(models):
    subprocess.run([sys.executable, '-m', 'bench.design_lint', model['input'],
                    '--max-candidates', '10000', '--report', Path(sys.argv[1]) / f'final-{i}.json'], check=True)
PYTHON
python -m bench.design_lint_ledger "$reports" > "$reports/candidates.csv"
cmp "$reports/candidates.csv" bench/design-lint/design-lint-revised-candidates.csv
```

With the same parts library and `ldraw-mujoco` installed, `python -m bench.design_lint_mesh_review` replays the four local clearance measurements for Copper Bean #1 and #166. It reconstructs the measured neighbourhoods from the archived evidence in a temporary directory. [Ledger comparison](../../bench/design_lint_ledger.py) · [Material review replay](../../bench/design_lint_mesh_review.py)

[Lint tests](../../tests/test_design_lint.py) · [Full-scene differential fixtures](../../tests/test_design_lint_differential.py)
