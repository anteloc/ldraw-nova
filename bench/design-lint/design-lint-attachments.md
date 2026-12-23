# Rectangular merge suggestions in attachment-based plans

> 2026-12-22: the pickup input was removed together with its source model, so its rows, paragraphs and contributions to the totals were deleted and the totals recomputed from the remaining inputs; the market stall moved to `examples/building-atlas/details/market-stall`. The original seven-input figures are in git history at `5c4ddd22`.

Copper Bean’s original plan now produces 101 well-supported suggestions, 318 conditional suggestions and 10 rejections. All 429 candidates received a decision. The absolute-placement control has the same physical evidence. Six of the model’s 1,022 occurrences have incomplete connector metadata, so both builds still report partial coverage. The 10 rejections would join separate assemblies at the candidate’s build step.

## Which dependencies matter

The root plan mounts `flat-one` on `shop`, `flat-two` on `flat-one`, and `roof` on `flat-two`. Each `attach` mates the fixed module’s named `roof` frame to the moving module’s `base` frame. The builder composes the support pose, fixed anchor, optional offset and inverse moving anchor. These anchors are explicit frames in their section definitions. All three remain meaningful when two bricks inside a section become one. The prior rule looked for any non-absolute placement in an affected ancestor, including the root. This withheld every candidate, even the 251 pairs in the root itself. [Original plan](../../examples/copper-bean/copper-bean.plan.json) · [Builder](../../ldraw_tools/builder.py)

The linter indexes section definitions and references once, including nested paths and repeated module mounts. It checks the hypothetical part at the resolved pose in every installed copy. It handles the source decision separately.

| Source dependency | Finding |
|---|---|
| Two independently placed leaves in a module mounted by named anchors | Retain the module’s ID, anchors, offset and all mounts. A direct replacement can qualify as well-supported. |
| A later `on: ID` reads either source leaf | Retain the seat. The report gives the target ID and stud offset expressed in the new support’s axes, including a changed offset when the ID stays the same. |
| An `on` or `under` selector reads either leaf through a direct or nested path | Keep the parent path. Match the old physical site by section-local position and outward axis. Report the new face and face-relative selector when unique. Check default roll where the builder uses the supporting footprint to choose it. |
| A member itself uses `on` or `under` | `source_review` identifies the authored bindings. The proposed transform is a geometric target. The constructor must express that target while preserving the original seats and construction order. |
| Derived members, mirrors, snap ranking, Technic seats/joins, flex routes, opaque imports or explicit structural/mechanism contracts | Source coverage remains limited. For example, changing a leaf ordinal can redirect a snap or invalidate a contract. The rule retains explicit unassessed reasons. |

In the rotated, twice-installed deck regression, a reader selects stud 1 on `two/rear`. Its successor is face `-Y`, stud 3 on `two/front`, at `[10, -8, 10]` in the deck definition. Rebuilding with that selector preserved the reader’s pose and both modules’ supports. A second fixture seats a 1×2 plate on stud 0 of `front` using socket 1. Keeping the same site widened the supporting footprint, changing the builder’s automatic roll from 180° to 90°. Expressing the original roll explicitly restored the exact pose. [Rebuild tests](../../tests/test_design_lint.py)

For a dependent seat the finding is conditional even when `geometry_status` is `accepted`. Each reader record retains its placement, source pointer and original binding. A null selector indicates that matching found no unique successor. Remaps are inputs to author review. Check downstream poses after rebuilding and keep intentional seams, strength, removability and construction order. [Source analysis](../../ldraw_tools/lint_plan.py) · [Agent contract](../../docs/agent/reference/cli.md#design-lint)

Three pairs in the first flat illustrate the distinction. The rule suggests `3010.dat` for `p0054` and `p0055` with preserved occupied sites. For `p0022` and `p0023`, the proposed `3008.dat` preserves all 16 sites, but potential matches rise from eight to 16 and existing overlap still needs review. The same catalogue replacement for `p0072` and `p0073` fails the separate-assemblies check. All three decisions use the flat in its original mounted position.

## Where build time went

Default build validation inspects the original scene once. Above 500 occurrences it skips contact matching and emits its usual coverage warning. Automatic lint uses that same geometry and computes the missing contacts once, on demand. Standalone lint explicitly requests contacts for the whole input, and keeps both its matched frames and broad-phase index for the trials. The regular validator continues to use its original matcher.

The costly operation was querying every stud in a large field, such as the baseplate, against each nearby receiving part. In pyldraw3 1.7.0 the stud must lie inside the receiving part’s local bounds expanded by the tolerance and within that tolerance of an entry face. For large fields and signed-permutation receiver orientations we discard studs that cannot meet those necessary conditions. The native matcher evaluates surviving features, determines the actual entry direction, selects competing sites and assigns confidence. The occurrence and feature identities in the evidence survive pruning. Smaller fields and other receiver orientations use the ordinary pair query. Managed Technic contacts retain their own matching rules. The full-scene reference remains available, including on unsupported matcher versions.

The supplemental baseline and local trials share the same feature-cell membership and prepared stud fields. Each trial still inspects the proposed catalogue part for each installed occurrence and evaluates changed neighbours, collision witnesses and component membership. No candidate recompiles the plan. The 429 old per-candidate authoring checks took 0.18 profiled seconds in total. In a separate detailed run on the mounted plan, formatting the full report took about 0.58 profiled seconds. Neither explains the original 30.45 seconds of build overhead. [Original baseline](design-lint-build.md) · [Contact filter and spatial index](../../ldraw_tools/contact_index.py)

Two `cProfile` runs used the identical absolute plan, normal summary output and no candidate limit. Times below are cumulative profiled seconds. Rows overlap.

| Phase | Before | After |
|---|---:|---:|
| Entire CLI process | 55.17 | 24.54 |
| Checked plan build, one call | 13.02 | 12.98 |
| Automatic lint | 39.79 | 9.36 |
| Complete missing contact baseline and construct index, one call | 21.20 | 3.91 |
| Assess 429 candidates | 18.14 | 5.19 |
| Find contacts incident on replacements | 15.39 | 2.59 |
| Inspect 441 replacement occurrences | 1.06 | 1.03 |
| Native stud entry-face test | 30.15 | 1.98 |
| Number of native entry-face tests | 802,070 | 46,497 |

The new source index took 0.002 profiled seconds to construct. The profiler recorded 58.3 million calls across the process, down from 138.5 million. The ordinary small-model build keeps the validator’s matched contacts. Its native matcher does not expose its internal grid, so lint constructs a local-trial index once if a candidate needs one.

## Whole-process measurements

Median wall seconds from three fresh CLI processes per configuration on one pinned logical CPU, with one OpenBLAS thread, CPython 3.12.12, pyldraw3 1.7.0 and the same official parts and repository shadows. Order alternated between rounds. The host also ran regression tests. Times include command startup, validation, MPD publication for builds and full JSON output for standalone lint. All inputs were plans, including the boarding-stairs wrapper for the existing MPD. Each build pair produced identical MPD bytes and validation summaries. Each standalone count agreed with its corresponding build.

| Plan | Well-supported | Conditional | Rejected | Unassessed | Build, lint off (s) | Automatic build (s) | Standalone lint (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Porch | 6 | 0 | 4 | 0 | 1.15 | 1.23 | 1.27 |
| Battlement | 0 | 1 | 0 | 0 | 1.31 | 1.25 | 1.20 |
| Market stall | 1 | 2 | 5 | 0 | 1.27 | 1.41 | 1.43 |
| Boarding stairs | 0 | 0 | 0 | 0 | 2.00 | 1.86 | 1.88 |
| Boombox | 0 | 9 | 6 | 0 | 8.85 | 8.78 | 7.16 |
| Copper Bean, authored | 101 | 318 | 10 | 0 | 9.25 | 14.74 | 12.68 |
| Copper Bean, absolute control | 101 | 318 | 10 | 0 | 9.28 | 14.62 | 12.79 |

Across the six distinct models there were 108 well-supported, 330 conditional and 25 rejected candidates. Boarding stairs and Copper Bean reported incomplete connector metadata for four and six occurrences respectively. Copper Bean also reported 215 adjacencies without a reviewed replacement size. No candidate budget was set. The on/off ranges overlap for Battlement, Boarding Stairs and Boombox. Their small negative median differences reflect timing variation.

On the same absolute control, revision `f48d2682` took 9.12 s without lint, 28.84 s with lint and 26.73 s standalone (three-run medians). The current automatic build takes 14.62 s. The added build time fell from 19.73 s to 5.34 s, a 73% reduction. The original integration report measured 30.45 s of additional time on a separate run. On the attachment-based plan automatic lint now adds 5.49 s and delivers all 419 suggestions. The previous branch skipped the contact baseline on that plan and returned 429 unassessed candidates, so its original-plan time measured different work.

## Differential evidence

All 429 decisions in the mounted plan and its control were compared with the Copper Bean MPD report from the previous full-scene verification. Status, reason, installed paths, effective colours, replacement part and transform, ordered contact endpoints, grades, confidence, collision witnesses and caveats agreed. Each of the 858 source pointers per plan resolved to the expected placement ID, part and authored colour. The full standalone candidate lists also matched their corresponding build reports, including source locations. Enabled and disabled builds of both forms reproduced the committed example MPD’s 75,803 bytes (SHA-256 `5a4aa4f553f1c21c30972880b0af819b0863828d50688712986d601f7ff0a504`). [Full-scene comparison and replay instructions](design-lint-revised.md#performance-and-verification)

The focused rule and differential suites passed all 58 collected cases, including all live repository comparisons against the native reference. The Copper Bean live reference test selects 25 candidates. The comparison above covers the remaining candidates using the archived full-scene evidence. The additional default-roll rebuild regression passed individually. The existing policy-study harness also ran successfully on all ten porch candidates.

The full suite ran in an isolated checkout with the same library and tool links as the build-integration run. It took 721.53 s and reported **858 passed, 78 failed and one skipped**. Comparing JUnit test IDs with the earlier 850/78/1 run, every existing test retained its outcome and all eight new cases passed. The focused run above covered the final scene-snapshot compatibility adjustment. The later automatic-roll regression adds one passing case outside the full-suite count.

## Reproduction

Run from the repository root with the pinned Python dependencies, parts and shadows. The benchmark launches a fresh CLI process for each command. Supply the temporary absolute control prepared from the three emitted module mounts as described in the [original benchmark](design-lint-build.md#end-to-end-overhead). For this exact fixture the emitted translations of `flat-one`, `flat-two` and `roof` are respectively `[0,-208,100]`, `[0,-368,100]` and `[0,-528,100]`, each with the identity rotation. Only those three placement expressions differ between the control and the original. Set `work` to the scratch directory containing the control. For comparison with the previous implementation, pass `--checkout` pointing to revision `f48d2682` with the same data and interpreter.

```sh
export OPENBLAS_NUM_THREADS=1
.venv/bin/python -m bench.design_lint_builds --rounds 3 \
    --models porch battlement market stairs boombox copper absolute \
    --absolute-control "$work/copper-absolute.plan.json"
./ldraw-agent build examples/copper-bean/copper-bean.plan.json \
    --output "$work/original.mpd" --report "$work/report.json"
.venv/bin/python -m bench.design_lint_rebuilds \
    examples/copper-bean/copper-bean.plan.json "$work/report.json"
.venv/bin/python -m cProfile -o "$work/build.prof" -m ldraw_tools.cli \
    build "$work/copper-absolute.plan.json" --output "$work/profiled.mpd"
.venv/bin/python -m pytest -q tests/test_design_lint.py tests/test_design_lint_differential.py
```

The rebuild check groups overlapping alternatives into four independent sets of 195, 130, 63 and 31 source edits. Each set starts from the original in memory. All four passed build validation. For every replacement, the part, colour and world transform agreed with the suggestion in every copy. The 612, 758, 896 and 960 unaffected installed occurrences in the four trials respectively kept their paths, parts, colours and exact poses. The three mount bindings survived intact. These checks cover source realization and pose preservation. Physical strength, clearance where only a bounding box is known, and the aesthetic value of a seam remain author decisions.
