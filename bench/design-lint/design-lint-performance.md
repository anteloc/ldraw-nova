# Rectangular merge lint performance

> 2026-12-22: the pickup input was removed together with its source model, so its rows, paragraphs and contributions to the totals were deleted and the totals recomputed from the remaining inputs; the market stall moved to `examples/building-atlas/details/market-stall`. The original seven-input figures are in git history at `5c4ddd22`.

The optimized rule produced byte-identical diagnostic JSON on all six evaluation inputs. On Copper Bean it assessed all 429 candidates in **21.58 s** including library acquisition and serialization, compared with **1,391.73 s** in the original implementation. Of the optimized total, **2.87 s** was candidate assessment and **17.65 s** was baseline geometry validation. The result contained 130 accepted and 299 unassessed candidates, with no budget exclusions.

## What runs once

An optional in-memory callback in `analyze_geometry` supplies the lint caller with the validated inspection, its document-specific part library, the adapted world-space connector frames used by the matcher, the full contact records and the optimistic component partition. The original source and assembly checks still run with all contacts. Validation diagnostics retain their original ordering and a failed baseline stops candidate generation. Plan source maps, MPD lines, definition-level enumeration and budget accounting use the existing paths. Ordinary builds request no snapshot.

The per-invocation `LintSceneIndex` uses stable occurrence IDs for geometry, frames, incident contact records and baseline component membership. Its connector-cell map and world bounding-box arrays are built on first use. There is no cross-model cache of poses, component IDs or document overrides. Each proposal starts with the same baseline. [Geometry evidence](../../ldraw_tools/geometry.py) · [Contact adapter](../../ldraw_tools/connection_adapter.py) · [Scene index](../../ldraw_tools/lint_scene.py)

## What changes during a trial

1. The existing rule checks every installed copy, then expands the actual replacement part at each copy’s world pose. Both old IDs are excluded from baseline neighbour queries. Each new occurrence takes the first old ID.
2. The index queries the pinned matcher’s feature reach with the same 0.25 LDU tolerance and inclusive 20 LDU spatial cells. This includes previously unoccupied cells and connectors beyond a body outline. It enumerates replacement–unchanged and replacement–replacement pairs across the entire installed root. The same pyldraw3 pair matcher receives both complete occurrences with all competing receptacles. Its per-pair tie-breaking, status, residual and feature identity are preserved. Results are ordered by the full matcher’s occurrence and feature keys. Equal-key ties retain generation order.
3. For each new bounding box, a vectorized scan selects possible overlaps with unchanged boxes. The combined local scene contains those neighbours and every replacement in original occurrence order. The existing sweep, oriented-box and rectangular-body tests select the same first relevant witness, including ties and collisions between changed copies. The coarse scan still costs O(installed occurrences) per replacement. It avoids building oriented boxes or running precise collision tests for distant parts.
4. The original rule compares occupied peer sites, lost and gained sites, confidence and collision evidence in its original decision order. An accepted pair must already share an unchanged support. Its two old vertices therefore belong to one baseline component. Equality of occupied external sites means that their replacement is adjacent to exactly the union of their previous peers. All unchanged–unchanged edges are pair-local and remain fixed. Together these conditions preserve the partition of all unchanged parts, including when a member was an articulation point. A lost or gained site prevents acceptance even if the global component count is unchanged. The differential tests also reconstruct the full trial partition for deliberately splitting and joining edits.

The local matcher is enabled for pyldraw3 1.7.0 and the original stable occurrence ordering. A different version, unavailable frames, nonmonotone ordering, or a managed Technic port on a changed member or replacement sends the trial through the original full-scene contact and collision code. Unchanged managed-to-managed contacts keep their validated fit evidence. The internal `reference=True` entry point independently reconstructs the original scene and runs whole-scene trials. Both paths use the same policy and diagnostic construction. [Rule implementation](../../ldraw_tools/design_lint.py)

## Six-model benchmark

Timings and memory are shown as **original → optimized**. The first pair is an uninstrumented end-to-end CLI measurement from process launch through complete JSON output. The other columns come from separate instrumented runs. Baseline seconds include geometry validation and, in the original, the duplicate root geometry and contact inspection. Candidate seconds sum the assessments, including the first use of the local spatial index. Enumeration, library acquisition, source validation, report formatting and interpreter startup are outside those two phase columns.

| Model | Budget | CLI wall s | Baseline s | Candidate s | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|
| Porch | 100 | 1.37 → 1.10 | 0.36 → 0.19 | 0.279 → 0.069 | 112.3 → 111.9 |
| Battlement | 100 | 1.24 → 1.08 | 0.42 → 0.33 | 0.001 → 0.000 | 112.2 → 111.4 |
| Market stall | 100 | 1.41 → 1.14 | 0.46 → 0.28 | 0.087 → 0.057 | 112.0 → 111.4 |
| Boarding stairs | 100 | 1.81 → 1.78 | 1.47 → 1.31 | 0.000 → 0.000 | 112.2 → 111.3 |
| Boombox | 100 | 15.04 → 7.40 | 14.08 → 7.44 | 4.798 → 0.147 | 149.1 → 148.9 |
| Copper Bean | 25 | 103.62 → 14.53 | 31.15 → 14.69 | 103.267 → 0.230 | 190.4 → 186.0 |

Copper Bean’s original instrumented baseline included 18.21 s of geometry validation plus 0.94 s to reinspect the root and 12.01 s to rematch its contacts. The optimized run spent 14.69 s in geometry validation and made zero duplicate root queries. Both perform the same validation work. Wall-time differences between single runs include machine load.

### Connector work

Occurrence pairs count generic narrow-phase `_paired_contacts` invocations. Feature tests count actual generic compatibility predicates and reviewed Technic fit predicates within contact queries. The feature counter runs separately to avoid adding its overhead to the timing columns. A pair discarded by an entry-face test can contribute an occurrence comparison and zero feature tests.

| Model | Baseline occurrence pairs | Trial occurrence pairs | Baseline feature tests | Trial feature tests |
|---|---:|---:|---:|---:|
| Porch | 194 → 97 | 549 → 49 | 528 → 264 | 1,826 → 528 |
| Battlement | 186 → 93 | 0 → 0 | 1,568 → 784 | 0 → 0 |
| Market stall | 252 → 126 | 120 → 19 | 2,000 → 1,000 | 696 → 248 |
| Boarding stairs | 106 → 53 | 0 → 0 | 1,374 → 687 | 0 → 0 |
| Boombox | 10,056 → 5,028 | 5,012 → 32 | 126,334 → 63,167 | 63,127 → 88 |
| Copper Bean | 16,016 → 8,008 | 71,997 → 94 | 100,650 → 50,325 | 453,218 → 912 |

Across the six model/budget combinations, 17 candidates reached a trial contact query. The optimized path used **0 full-scene fallbacks out of 17**, for **0 s** of fallback work. A separate forced-fallback run on the porch exercised all six trials. Their complete candidate assessments took **0.208 s** together, with 549 pair comparisons. The baseline still ran once and the report matched the original. Candidates stopped at an earlier policy check do not count as fallback opportunities.

### Copper Bean with larger budgets

These total times come from the same instrumented entry point for both revisions. A budget of 100 is the CLI default. A budget of 100,000 exhausts the search space of this file. Fallbacks were zero at every budget.

| Budget | Assessed / enumerated | Trial queries | Total s | Validation s¹ | Candidate s | Trial occurrence pairs | Peak RSS MiB | Accepted |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 25 | 25 / 429 | 9 | 135.59 → 15.87 | 18.21 → 14.69 | 103.27 → 0.23 | 71,997 → 94 | 190.4 → 186.0 | 9 |
| 100 | 100 / 429 | 70 | 783.46 → 17.95 | 14.20 → 15.58 | 757.91 → 1.15 | 560,017 → 1,015 | 190.7 → 186.2 | 70 |
| 100,000 | 429 / 429 | 135 | 1,391.73 → 21.58 | 13.83 → 17.65 | 1,366.28 → 2.87 | 1,079,803 → 2,299 | 192.3 → 187.5 | 130 |

¹ Validation here is the original model’s geometry check only. Total time also includes any duplicate inspection in the original algorithm. The indexed run performed 6,448 individual trial feature tests at the default budget and 11,762 across the entire file. At full coverage the 299 unassessed decisions comprised 276 unverified mating sites, 18 pairs without shared stud support, four weaker contact grades and one unexplained collision envelope. The full reports for both extended runs matched the original, including every site and source location.

The dominant remaining cost on this model is validating the original assembly. A future caller that already holds an equivalent **all-contact** validation snapshot could reuse that evidence. Nova’s normal automatic contact mode can skip contacts on large builds, so a build that lacks full evidence cannot assume the same cost or coverage. This increment leaves lint opt-in. The comparison measures matcher evidence and cannot establish physical equivalence or part–colour availability.

## Verification and reproduction

The complete test suite ran on both revisions in isolated checkouts with the same official parts, repository shadows, CPython 3.12.12 and pytest 9.1.1.

| Revision | Passed | Failed | Skipped | Wall s |
|---|---:|---:|---:|---:|
| Original implementation, `0e195253` | 818 | 79 | 1 | 359.44 |
| Optimized implementation, `25c11e0e` | 830 | 79 | 1 | 537.25 |

All 897 unchanged test IDs had identical outcomes, including the same 79 failures and skip. One previously passing lost-site test now runs against both match paths and passed twice. Eleven additional cases passed. The full-suite failures predate this change in this environment, including existing Technic, flex, review-tool and sandbox-dependent fixtures. The repository differential cases took 185.9 s within the optimized suite (seven cases at the time of measurement).

The differential tests compare entire reports on all repository inputs. Synthetic trials compare ordered contact objects with residuals, exact collision dictionaries and graph partitions against full recomputation. They exercise a bridge removal that splits one component and joins another, a cap bridging independent supports, two simultaneous replacements with competing coincident seats, rotated and repeated nested placements, an obstruction in only the second copy and a forced version fallback. Source pointers, effective colours and first decisive reasons are included in report equality. All inspected repository inputs retain their original committed bytes. [Differential tests](../../tests/test_design_lint_differential.py) · [Rule fixtures](../../tests/test_design_lint.py)

Benchmarks used a warm library index, a fresh process for each configuration, CPython 3.14.4, pyldraw3 1.7.0, an AMD Ryzen 9 8945HS and one OpenBLAS thread. Both revisions used identical input paths, the same library and repository shadow tree, and the same budgets. The uninstrumented measurements ran the CLI module in alternating revision order. Instrumented totals run from Nova imports through library acquisition, lint and JSON serialization. Peak RSS is the operating system’s high-water mark for the whole worker, including native allocations. Times are observations from single runs on a shared host. Pair counts and report equality are deterministic.

From the repository root with Nova’s environment and library configured, run the following in separate processes. `--reference`, `--force-fallback` and `--count-features` belong to the benchmark harness. An optional `--report` writes to a new file for a full JSON comparison.

```sh
.venv/bin/python -m bench.design_lint examples/copper-bean/copper-bean.mpd --max-candidates 25 --reference
.venv/bin/python -m bench.design_lint examples/copper-bean/copper-bean.mpd --max-candidates 25
.venv/bin/python -m bench.design_lint examples/copper-bean/copper-bean.mpd --max-candidates 100000 --count-features
.venv/bin/python -m bench.design_lint examples/building-fittings/porch/scene.plan.json --force-fallback
.venv/bin/python -m pytest -q tests/test_design_lint.py tests/test_design_lint_differential.py
```

[Benchmark harness](../../bench/design_lint.py) · [Pre-optimization visual evaluation and input fingerprints](design-lint-evaluation.html)
