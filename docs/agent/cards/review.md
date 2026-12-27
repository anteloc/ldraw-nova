# Review card

```sh
./ldraw-agent review output/TASK/model.plan.json --outdir output/TASK/review
```

`review` rebuilds the plan and runs every check. It writes the BOM, renders previews (home, top and front; choose others with `--views home front back left right top bottom`) and compares the renderer's BOM with the model's. Rerunning on an unchanged plan reuses the bundle, and a changed plan replaces it; `--force` recomputes anyway. Files you add to the bundle stop the review, so keep notes outside it.

The first field it prints, `tell_user`, is one line for the user: where the model stands, and its first pictures. Paste it into the chat as it is after every review, failed ones too.

Ordinary reviews run `ldraw-mujoco interference` on the frozen assembly. After moving parts, use `review PLAN --no-render` and inspect the named source lines. A section checks its own geometry; review the parent after installation. Run `review PLAN --mujoco` when support or balance is uncertain. This runs interference, support, a five-second hold and the [buildability](#buildability) count.

If the hold reports movement, open each reported `xray/hold-failure-*/mosaic.png` and its full-size close-ups. The board marks the moving occurrences in magenta in their assembled positions. The labels identify the instance, source line and displacement. Preserve these intermediate boards through repair. Headless checks provide a replay command for each board. Edit the plan or generator, use fast interference reviews while adjusting placements, then repeat the full check. Record the checker duration under validation.

## Review lint suggestions

After structural changes and before finalizing, read the estimated savings in the build summary. Lint considers straight runs of two to four plain bricks, plates, tiles or compatible slopes. It never edits the model.

1. Use `build PLAN --report FILE`. Read `lint.optimization.recommended` as one-based candidate numbers. These edits use disjoint placements and have been checked together at the proposed poses. Other candidates may overlap. Never add up all their savings.
2. Prioritize `low_risk` seams. For `visible_seam` and `unknown`, compare each installed copy with the brief and renders. Preserve intentional joints such as paving patterns, facet lines and removable covers. Even an `accepted` change can spoil a design.
3. Check per-copy caveats on `conditional` edits. For `source_review`, keep named anchors and seats, remap dependent paths and selectors, and verify positions and orientations after rebuilding. Apply chosen changes in the generator or plan. Compare renders and rerun lint and interference checks. Repeat while worthwhile.
4. Record retained placements and reasons outside the review bundle. Strength, assembly order and function matter. Check connector, optimization and assessment coverage separately. Complete connector data can coexist with unsupported parts. A finished model may retain suggestions.

## Look at the model

1. Open the previews, paste `tell_user` into the chat, and compare silhouette, proportions and colours with the brief, at thumbnail size and full size.
2. Look closely at every placement a warning names. To render one module alone, or in its parent:

   ```sh
   bin/ldraw-xray render output/TASK/review/model.mpd --section NAME.ldr --view home -o output/TASK/xray/NAME
   bin/ldraw-xray render output/TASK/review/model.mpd --section NAME.ldr --parent model.ldr --highlight section --ghost --view home -o output/TASK/xray/NAME-in-place
   ```

   The [xray guide](../guides/xray.md) has more views, including stud maps and cutaways.
3. Fix what you see in the plan, then review again.
4. **Vehicles:** do the mandatory [silhouette pass](../guides/design-models.md#soften-blocky-vehicle-silhouettes). Render the outline before and after rounding the blocky edges with SNOT curves, keep both boards, and say in the final response what was rounded.

Checks cannot tell whether a model looks right; the images can. Neither checks nor images prove clutch, strength or motion.

## Deliver

Work in this order, where MODEL is `output/TASK/ai-NAME.mpd`:

```sh
./ldraw-agent finalize MODEL          # building steps and metadata, after the last successful build
./ldraw-agent review MODEL --final    # full check and seven views: open them all
./ldraw-agent schematics MODEL        # the sheets: open them all
# write output/TASK/metrics.md
./ldraw-agent deliver MODEL           # the user's files and the results card
```

`deliver` makes these files, and they are all that the user gets for **each model**:

| Deliverable | Files in `output/TASK/` |
|---|---|
| Model | `ai-NAME.mpd` for LDraw and `ai-NAME.glb` for Blender |
| Schematics | `schematics/*.png` and `schematics/ai-NAME-schematics.pdf`, the same sheets as images and as one vector PDF |
| Metrics | `metrics.md`, which you write before running `deliver`: see [timing](#timing). `deliver` adds the [buildability](#buildability) |
| Rebrickable parts list | `ai-NAME-rebrickable.csv` |

It prints the results card, a Markdown table with links to these files. End your final message with that table and the line below it, exactly as printed. The line offers a [building manual](#building-manual) and says how long it would take. Above the table, write a few sentences at most: what changed from the design, what you rounded on a vehicle, and open problems.

`deliver` reports a problem on a line that starts with `Tell the user, above the card:`. If you can fix the cause quickly, do so and run it again. If not, deliver the card as it is and say what is missing: one failed file does not hold back the others.

Name the model `ai-` plus its name in lowercase words joined by hyphens, such as `ai-wanderer.mpd` or `ai-ford-mustang.mpd`; `finalize` refuses any other name. Use a separate directory for each model. Everything else there is a working file: plans, generators, drawing scripts, reports, final views and xray boards. Do not link or attach them unless the user asks.

### Schematics

Draw them last, from the finalized and reviewed MPD, and again whenever it changes:

```sh
./ldraw-agent schematics output/TASK/ai-NAME.mpd
```

The first run writes and draws `overview.py`, `cuts.py`, `plans.py` and `submodels.py`. Open every image. In `cuts.py` and `plans.py`, move the cuts to where they show how the model is built, such as through a stair, a joint or a mechanism, and rerun; the command keeps your edits and also draws any script you add. Use `--section NAME.ldr` for a submodel worth its own sheet.

### Building manual

Make it only when the user asks for it, as a large model takes minutes and many are never built:

```sh
./ldraw-agent instructions output/TASK/ai-NAME.mpd
```

It draws the [building steps](#building-steps) of the MPD into `ai-NAME-instructions.pdf`, a vector PDF, and prints a row for the results card with its link. Give the user that row. Look at a few pages first: the cover, a step that places a submodel, and the last step.

- A submodel is built right before the step that places it, on a coloured background. `x2` means that you need two of it. When a later step needs the same one again, it names the steps that showed how to build it.
- New parts have a green outline. Two arrows in a circle say that the model is seen from another side than in the step before.
- Misplaced parts are magenta, as in the schematics. They come from the final review, so a model that changed after it shows none, and its cover says "not checked".

After a change to the model, `deliver` offers the manual again: the old one no longer fits.

### Building steps

A person builds the model by following the steps in the MPD. `finalize` puts them in order by itself, so spend no time on them in the plan. It:

- takes each submodel apart, the innermost first, and turns that around, so nothing is in the way of a part when its turn comes. Your own order stays where it works;
- adds at most 10 parts or submodels in one step, and starts a new step where a plate or tile would hide another one of the same step;
- moves parts out of a submodel, into the model around it, if they would keep that submodel from going in. No part changes its position or colour.

`building_steps` in its output says what changed. Act on two fields only:

- `remove_or_replace` names the parts that no order can put in place. Remove or replace them in the plan, rebuild, and run `finalize` again.
- `error` says that the old steps stayed. Deliver the model anyway and tell the user.

A submodel may be in loose pieces, or fall apart in the hand, until the model around it holds it. That is no fault: stability depends on how a submodel is held, so only the whole model is judged on it. The final review follows the steps once more and warns with `buildability.steps` if one is hard to follow.

### Buildability

People build from the schematics, and one part in the wrong place can stop them or bring the model down. So the final review counts the parts that are **not placed correctly**. These are parts that:

- overlap another part;
- float or sit off their studs;
- move under gravity in the five-second hold. This is known only when no part overlaps or floats;
- have no building order: each part fits where it is, but no order of steps, not even with subassemblies, puts them together. A model can pass every other check and still have this fault. `buildability.locked` names the parts, and the one to remove or replace first.

It also counts the parts that only those parts hold. What remains, as a percentage of all parts, is the **estimated buildability**: only building the model for real can prove it, so always say "estimated" to the user. Aim for 100%. If you deliver less, tell the user which parts are concerned.

The user sees these numbers in three places: on the results card, in the title block of every sheet, and in `metrics.md`, below the two times and in a section at the end that lists the parts. `deliver` writes them all, so do not write them yourself. They count for the model that the final review saw: after a change they read "not checked" until you repeat it.

Every sheet also shows the misplaced parts themselves, in pure magenta, a colour that no brick has, and explains it in a legend. They are drawn over the parts that hide them. A sheet that you add does the same with `misplaced`, `mark` and `legend` from `_model.py`; `overview.py` shows how.

The numbers do not cover how strongly bricks grip, room for fingers, curved parts in the way of others, or whether a part is sold in its colour.

### Timing

`metrics.md` starts with these two lines, which `deliver` reads for the results card and the title blocks:

```text
**Work time:** 1343 s (00:22:23)
**Waiting time:** 180 s (00:03:00) for plan and design approval
```

Read the clock with `date +%s` as your very first action, right before you stop to wait for the user, and as your first action after each answer. Waiting time is the sum of those waits, with the reasons: `0 s (00:00:00)` if there were none. Work time is everything else from the brief until you run `deliver`, planning included; say so in the file.

Start a timing log before planning, and update it throughout the task. In plan mode, only read the clock, and write the log once the plan is approved. Record start/end timestamps, elapsed time and measurement source for planning, construction/part research, plan or generator authoring, build/check execution, repairs, rendering/xray, visual inspection and metadata/finalization. Include setup or other stages when used, plus retries and failed commands. Mark unused stages `not run`.

Write every duration, per stage and in total, in seconds followed by its `hh:mm:ss` translation, so nobody has to convert by hand: `4523.4 s (01:15:23)`, `42 s (00:00:42)`. Round `hh:mm:ss` to the nearest whole second, pad each field to two digits and do not wrap hours past 24 (`93784 s (26:03:04)`); show no unit smaller than seconds. Keep the seconds value as measured.

For each stage, distinguish wall time, tool execution time and agent/model thinking time. Use tool/runtime telemetry for measured durations. `LDRAW_AGENT_TRACE` can record `ldraw-agent` command durations to an internal JSONL file; create its parent directory first and verify entries were written. Time other tools separately. Include total elapsed generation time, total tool execution time and per-agent/model thinking time where available. Report the actual agent/model names and versions used.

If the runtime does not expose thinking time or another measurement, write `unavailable` with the reason. Do not equate elapsed time minus tool time with thinking time: it can include scheduling, waiting and other overhead. Label any estimates and their method. State units, timing boundaries and overlaps; parallel tool/agent durations are cumulative and must not be added to wall time as if sequential. Metrics describe durations, not private reasoning transcripts.

### MPD metadata and final verification

Set the plan's `author` to the actual contributing agent/model names and versions, and `license` to `CC-BY-NC`. Override section authors when contributions differ; include all contributors in the root header. Use the runtime's supplied version/model identifier, never an invented version; explicitly record `version unavailable` if it is not exposed.

Prefix the root section's `description` with `[AI-GENERATED] ` exactly once. This writes the internal main-model title as `0 [AI-GENERATED] <model title>` immediately after its `0 FILE` line. Keep the `ai-NAME.mpd` filename, section names, `Name:` fields and references unchanged; renaming the file after finalizing means finalizing and reviewing it again.

Each AI-generated section's header must contain, before its geometry:

```text
0 Author: <agent name and version; model name and version; other contributors as applicable>
0 !LICENSE CC-BY-NC
0 Allows sharing and adapting for noncommercial purposes only, with attribution to the AI that authored the current model.
0 !KEYWORDS AI, AI-generated
```

These are section headers inside the MPD, not comments before its first `0 FILE`. Preserve existing authors/licences in imported third-party model or part blocks; do not relabel them as AI-created. The main model and newly generated submodels always receive the required metadata.

The plan schema has `author`, `license` and section `description`, but no field for keywords or the licence comment. Keep `license` a single-line value and add no unsupported plan keys. After the final successful build, run `./ldraw-agent finalize output/TASK/ai-NAME.mpd`. It adds the comment below each generated section's `0 !LICENSE CC-BY-NC` line and the keywords after it, keeps the CRLF line endings, and checks the filename, the title prefix and the authors. Run it again after every rebuild; it never duplicates a line. Do not write your own script for this or edit the managed review bundle.

Keep the successful plan review for declared structural/flex checks, then review the finalized MPD itself so the final images and reports correspond to the delivered bytes:

```sh
./ldraw-agent review output/TASK/ai-NAME.mpd --final --outdir output/TASK/final-review
bin/ldraw-xray board overview output/TASK/ai-NAME.mpd --output output/TASK/xray/final-overview
```

An MPD review does not replace plan-declared checks. Open the final previews and the board. Paste `tell_user` and the board into the chat. Verify the `ai-NAME.mpd` filename, the single `[AI-GENERATED]` prefix on the internal main-model title, the exact licence/comment pair and other headers in every generated section, and byte equality with `final-review/model.mpd`; never deliver an old successful model after a failed rebuild. If the finalized MPD changes, repeat the final review, `schematics` and `deliver`.
