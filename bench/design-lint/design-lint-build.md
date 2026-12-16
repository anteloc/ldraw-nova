# Design lint in the build workflow

A successful `ldraw-agent build` writes the validated MPD and evaluates `design.merge-rectangular` on the in-memory model. The build summary includes counts for all four outcomes, at most one example of each suggestion status, and coverage. The complete build report includes the source placements, replacement transforms and per-copy evidence. Both build and standalone lint assess all eligible proposals by default. Standalone `--max-candidates N` remains available for a bounded investigation. [CLI contract](../../docs/agent/reference/cli.md#design-lint)

## What is reused

- Build passes the parsed plan, generated model, source map, validation diagnostics and geometry snapshot to the same evaluator as standalone lint. Summary pagination has no effect on the snapshot.
- When validation matched contacts, lint uses the retained connector frames, contacts and component partition. Its first contact-dependent candidate creates the shared scene index. The evaluator still inspects each hypothetical replacement part and uses the existing neighbourhood checks and full-scene fallback.
- Above 500 occurrences, default validation skips contact matching. Lint enumerates candidates on that same geometry and computes its own contact baseline **once**, only if a candidate reaches the interface checks. The build's `geometry.contacts_checked` and validation diagnostics still describe the validation that ran. Explicit `--contacts none` preserves geometric enumeration and marks contact-dependent candidates `unassessed` with reason `contacts_disabled`.
- Coverage reports incomplete connector metadata even when every enumerated candidate received a decision. A lint exception after publication produces `lint.coverage.status = unavailable` and an error message. Failed validation retains its normal diagnostics, draft handling and exit code. `build --no-lint` omits this stage. The standalone command remains useful for MPDs, LDRs and detailed investigation of plans.

The measurements below describe the first build integration. The subsequent investigation covers source dependencies, rebuilt mounts and the revised matcher timings. [Attachment and performance evaluation](design-lint-attachments.md)

## End-to-end overhead

Median wall seconds from three fresh CLI processes per configuration, including startup, validation, MPD publication and summary output. Runs used CPython 3.12.12, pyldraw3 1.7.0, installed official parts, repository shadows, one OpenBLAS thread and default validation contacts. The six-run order was off, on, on, off, off, on. Differences below are differences of medians on a shared host.

| Plan | Physical placements | Lint disabled | Automatic lint | Added time | Result |
|---|---:|---:|---:|---:|---|
| Porch | 36 | 0.895 s | 0.997 s | 0.102 s | 6 well-supported, 4 rejected |
| Copper Bean, as authored | 1,022 | 8.209 s | 8.795 s | 0.586 s | 429 unassessed in the authoring context |
| Copper Bean, absolute-placement control | 1,022 | 10.536 s | 40.986 s | 30.450 s | 101 well-supported, 318 conditional, 10 rejected |

Copper Bean has three top-level `attach` placements. The existing rule withholds edit recipes in affected dynamic plan contexts. It reported all 429 pairs as `dependent_placement_context` and skipped the contact baseline because no pair needed it. One normal build printed 1,314 bytes of summary and saved 1,276,016 bytes of detail with `--report`. For the control, a temporary copy of the plan expressed those three mounts as absolute positions and matrices from the emitted root section. This changes the authoring information available to the rule. All 429 proposals then reached a decision. Six occurrences still had incomplete connector metadata. The control demonstrates the real cost of automatic analysis when a large build needs contact matching and hundreds of local trials. Times for the control ranged from 9.232–14.261 s disabled and 37.745–45.538 s enabled.

The MPDs matched both the pre-integration build bytes and the committed example MPDs in every run. Porch produced 2,633 bytes (SHA-256 `49d1f1ff007becb62bc9cf993bfa3a20273c7336dcd02c6628c494a12c06d86a`). Both Copper Bean plans produced 75,803 bytes (SHA-256 `5a4aa4f553f1c21c30972880b0af819b0863828d50688712986d601f7ff0a504`). The enabled and disabled summaries agreed on every validation field after removing the output path and advisory lint.

To reproduce the paired measurements, run these commands against `examples/building-fittings/porch/scene.plan.json` and `examples/copper-bean/copper-bean.plan.json` with the same library. Use a fresh output directory and keep it outside the examples.

```sh
work=$(mktemp -d)
plan=examples/copper-bean/copper-bean.plan.json
export OPENBLAS_NUM_THREADS=1
time ./ldraw-agent build "$plan" --output "$work/off.mpd" --no-lint --force
time ./ldraw-agent build "$plan" --output "$work/on.mpd" --force
cmp "$work/off.mpd" "$work/on.mpd"
```

For the control, pair each root plan entry in step order with the corresponding type-1 line of the emitted root FILE block. For the three entries with `attach`, replace that field with `at` from the line's XYZ and `matrix` from its nine row-major rotation values. Preserve all IDs, steps and submodel definitions. Repeat the two builds on the temporary plan and compare the MPDs to the original.

## Regression coverage

With `--no-shadow`, the porch build passed, reproduced its original MPD, and reported partial coverage across 36 placements. All ten proposed pairs reported `incomplete_member_connectors`.

Integration tests exercise both suggestion statuses, full-report agreement with standalone lint, summary and quiet output, opt-out, missing contacts, non-fatal lint errors and validation failures that preserve an existing MPD. Two decks and 167 decks exercise automatic matching on either side of the validation threshold. The 501-placement case checks that all 167 candidates are assessed, with a single baseline geometry inspection and one baseline contact match. [Integration tests](../../tests/test_design_lint.py)

The focused rule, build workflow, report and CLI-reference suites passed all 62 tests. The full suite in an isolated checkout with the same library and tool links as the recorded rule-revision run took 642.25 s, with 850 passed, 78 failed and one skipped. Comparing test IDs with the earlier run (844 passed, 79 failed, one skipped), every current failure and the skip were already present. The reading-budget test now passed. All five tests added since that run passed, including the four build-integration cases and the earlier stationary-contact fallback test. All seven repository comparisons against the full-scene reference passed. The construction workflow's required reading measured 5,689 estimated tokens against the 6,000-token target.
