# Process report: building the studs-forward boombox

> Copied on 2026-12-13 from the original run's `output/boombox/process-report.md`. Paths in the text and link text are those of that run; links point to where those files live now (see [relocation](../evidence/relocation.json)). Session-scratchpad files were not kept.

**Goal:** follow [instructions.md](../../../instructions.md), then design and deliver an impressive SNOT (studs-not-on-top) model of my own choosing.

**Result:** a retro boombox with 392 parts. Checks, BOM, render and BOM comparison all pass, with exit code 0. Its studs face up, forward, backward and to both sides.

**How to read this report:** steps are numbered in the order I ran them. Each step gives:
- **Action:** what I ran or wrote.
- **Why:** the reason for it.
- **Output:** what came back and what it meant.
- **Files:** formatted as `path: what it is, why it was needed, how it was used`.

Failed or wasted attempts are listed as their own steps.

Some helper files live in the session scratchpad, a temporary folder that may disappear: `<session scratchpad>/`. Each one is listed below with its full path.

---

## Phase A — Orientation

### 1. Read the instructions and list the repo
- **Action:** `cat instructions.md`, then `ls` of the repo root.
- **Why:** the task began by asking me to read it, and it defines the required workflow: brief → plan → build → review → repair → deliver.
- **Output:** the workflow, the coordinate rules (−Y up, 20 LDU stud pitch, 24 LDU brick, 8 LDU plate), a table of guides by topic, and the delivery checklist. Untracked SNOT files in the root (`torus-snot.ldr`, `30581-Tropical-Parrot-snot.ldr`) showed this branch is about SNOT work.
- **Files:**
  - [instructions.md](../../../instructions.md): the agent workflow, needed because the task named it, and used as the checklist for every later phase.

### 2. Check the toolchain and read the SNOT guide
- **Action:** `./ldraw-agent doctor`, `echo $LDRAW_DIR`, `cat docs/agent/snot.md`.
- **Why:** the instructions require `doctor` first, and the guide table points SNOT work to `snot.md`.
- **Output:** Python packages, the parts library, LeoCAD and `jev-rerank` were all present, and `LDRAW_DIR` was set, so nothing needed installing. The guide's rule: start from a real sideways connector (side-stud brick or bracket), and compute each part's origin as `target − R·socket`.
- **Files:**
  - [docs/agent/snot.md](../../../docs/agent/guides/snot.md): the SNOT method guide, needed for the connection rules, and used to adopt the "rotate a whole submodel onto side studs" approach.
  - `<LDraw library>`: the parts library reported by `doctor`, needed for all part lookups, and read by every later `part`/`build`/`review` call.

### 3. Study the parrot SNOT example
- **Action:** listed `examples/snot/`, then read the parrot README and `head.plan.json`.
- **Why:** the SNOT guide says to start from this reviewed example.
- **Output:** an example of turning a 1×2 jumper sideways with an explicit `matrix`, and of offsetting its origin by plate thickness (8 LDU) from the stud plane. This confirmed that a plain JSON plan with `at` + `matrix` is enough; no special SNOT format is needed.
- **Files:**
  - [examples/snot/parrot/README.md](../../../examples/parrot/README.md): the walkthrough of the example, needed to understand the stages, and used for its conventions (front = −Z, stud-plane offsets).
  - [examples/snot/parrot/head.plan.json](../../../examples/parrot/head.plan.json): a working SNOT plan, needed as a syntax and matrix reference, and used as the model for my placement records.

### 4. Read the plan guide
- **Action:** `cat docs/agent/plans.md`.
- **Why:** I needed the exact plan format and the placement modes.
- **Output:** the plan rules: `version`/`author`/`sections`/`steps`, and the placement modes `at`/`on`/`attach`/`snap`. The `on` mode only works for upright parts, so all sideways parts must use `at` + `matrix`. A Python generator is the right fit for loops and grid maths.
- **Files:**
  - [docs/agent/plans.md](../../../docs/agent/reference/plans.md): the plan format guide, needed to write a valid plan, and used to choose `at` + `matrix` and a Python generator.

### 5. Read the visual-design guide and a small example
- **Action:** read `docs/agent/visual-design.md` and the mini-truck-cab README.
- **Why:** the instructions say correct geometry is not enough; the model must also look good.
- **Output:** what the design brief must cover (silhouette, focal hierarchy, palette roles, depth, quiet areas). It also gave the review questions I later asked of every render, and the `part-board` command for comparing parts visually.
- **Files:**
  - [docs/agent/visual-design.md](../../../docs/agent/guides/design-models.md): the design and review method, needed for the brief and the visual review, and used as the checklist in steps 24–43.
  - [examples/reference-atlas/mini-truck-cab/README.md](../../../examples/4915-tractor-unit/README.md): a second SNOT example mentioned by the guide, needed for context, and only skimmed.

### 6. Read the geometry guide and check repo state
- **Action:** `cat docs/agent/geometry.md`, `git diff --stat`, `ls output`.
- **Why:** to learn the stacking rules, and to know what is uncommitted on this branch so I wouldn't touch it.
- **Output:** the stacking rule (`y_upper = y_lower − body height`), the warning that a bounding box is not a stacking height, and how to read overlap and connection reports. The branch had uncommitted edits in docs and `connection_adapter.py`, so I kept all new work under `output/`.
- **Files:**
  - [docs/agent/geometry.md](../../../docs/agent/guides/place-parts.md): the placement and physical-review guide, needed to read the overlap and connection reports, and used when classifying overlaps in steps 27 and 35.
  - `output/`: the work area, where the instructions put new files, and the place I wrote everything.

### 7. Read the snapping guide and the adapter change
- **Action:** read `docs/agent/snapping.md` and `git diff ldraw_tools/connection_adapter.py`.
- **Why:** the uncommitted adapter change is about SNOT parts, so I needed to know what the checker can and cannot verify.
- **Output:** the adapter now treats the deep underside sockets of 22885/67329/47457 as possible stud connections. So a wall of 22885 side-stud bricks can be checked by the tool, which made 22885 the safe choice. The guide also warns that sockets set back inside a part can be missed; this explained the dish result in step 28.
- **Files:**
  - [docs/agent/snapping.md](../../../docs/agent/reference/connections.md): the connector and collision guide, needed to read "potential" vs "confirmed" evidence, and used in the final evidence notes.
  - [ldraw_tools/connection_adapter.py](../../../ldraw_tools/connection_adapter.py): the checker's connection adapter, needed to know which parts it supports, and used to pick 22885 for the front wall.

### 8. Choose the subject
- **Action:** a design decision, with no command.
- **Why:** the user left the subject to me.
- **Output:** a boombox. Its front can be one large sideways panel, it is recognisable at thumbnail size, all its angles are right angles (so every coordinate is exact and checkable), and it fits under the checker's 500-part limit for automatic contact checks.
- **Files:** none.

---

## Phase B — Find and measure parts

### 9. CLI help
- **Action:** `./ldraw-agent --help`, `examples --help`.
- **Why:** to see which commands exist.
- **Output:** the list of commands (search, part, part-board, colours, matrix, build, review, inspect, render, manual, discover…).
- **Files:**
  - [ldraw-agent](../../../ldraw-agent): the CLI wrapper, needed for every tool call, and run from the repo root.

### 10. Keyword part searches (one failed attempt)
- **Action:** `./ldraw-agent search parts` for cassette, boombox, speaker, dishes, side-stud bricks, brackets, round plates, headlight, handle, grille, jumper, bar, antenna.
- **Why:** to find real part IDs for each role.
- **Output:** the first run printed `None` for every ID because my one-liner read the wrong JSON key. I checked the output format (`code`, `description`) and reran. Useful finds: 22885, 30414, 11211 (side-stud bricks), 3960 and 44375b (dishes), and 2412b (grille tile).
- **Files:** none written; the results were read in the terminal.

### 11. Jev availability check
- **Action:** checked that `jev-rerank` is installed, that `data/ldraw-info.db` exists and that the API key is set (without printing it). Then ran the documented one-result test query.
- **Why:** the instructions require this check before any semantic search.
- **Output:** the first run's parse failed because error text was mixed into the output. Viewing the raw output showed success (exit 0, with tokens used). In step 45 I confirmed `api_calls = 1`. Conclusion: Jev was available.
- **Files:**
  - [docs/agent/reference-discovery.md](../../../docs/agent/guides/find-references.md): the discovery guide, needed for the check procedure, and its exact command was run.
  - [data/ldraw-info.db](../../../data/ldraw-info.db): the part-description database, required by Jev, and passed as `--db`.

### 12. Inspect side-stud bricks and brackets
- **Action:** wrote a helper script that prints each connector's position and direction, then ran it on 22885, 30414, 11211, 99780, 99781 and 3956.
- **Why:** the guide says to get directions and positions from real connector data, not part names.
- **Output — the key fact of the design:**
  - 22885 is 40 LDU tall, with side studs at Y 10 and 30 below its top, facing −Z.
  - So stacked 22885 courses give a continuous 20 LDU vertical stud grid (40 = 2 × 20), which matches the stud grid of a sideways plate.
  - 30414 and 11211 have only one side-stud row, 10 LDU below their top.
- **Files:**
  - `<session scratchpad>/pinfo.py`: the connector summariser, needed because the raw `part` JSON is very long, and reused in steps 13, 18, 19 and 31.

### 13. Inspect round plates, dishes and arches
- **Action:** more searches, then the helper on 60474, 11213, 44375b, 3960, 4740, 4150p01, 6108 and 18674.
- **Why:** to choose the woofer cone and work out how it mounts.
- **Output:** the 6×6 inverted dish (44375b) mounts at 8 LDU below its top and its rim reaches 16. So the rim hangs 8 LDU below the mounting surface. To keep the rim clear of the base studs, the dish needs two stacked 2×2 round plates as spacers.
- **Files:** none written.

### 14. Search printed tiles (harmless exit 1)
- **Action:** searches for equalizer, gauge, dial, display, meter, buttons, knob, switch, tuner, reel, digital, volume.
- **Why:** printed tiles give recognisable detail at this scale.
- **Output:** found the tape-reels tile (3069bp02), digital display (3069bp08), gauges (3068bp70), knob (14769p0v) and round grille (4150p01). The exit code 1 only meant the last search ("volume") found nothing.
- **Files:** none written.

### 15. Visual shortlist of detail parts
- **Action:** `part-board` for 12 candidates, then stitched the renders into one contact sheet.
- **Why:** to choose by appearance, not by name.
- **Output:** chose the reels, knob, grille, gauges and digital tiles, plus the plain 44375b dish.
- **Files:**
  - [output/boombox-shortlist/](shortlist/): one folder per candidate with a render and a small MPD, needed for visual comparison, and its images went into the contact sheet.
  - `<session scratchpad>/shortlist.png`: the contact sheet, needed to see all 12 at once, and opened to choose.

### 16. Colour codes
- **Action:** `./ldraw-agent colours` lookups by code and by name.
- **Why:** the palette needs valid LDraw colour codes.
- **Output:** 0 Black, 179 Pearl Silver, 72 Dark Bluish Grey, 383 Chrome, 71 Light Bluish Grey, 4 Red, 57 Trans Orange, 36 Trans Red, 34 Trans Green.
- **Files:** none written.

### 17. Measure building parts (one failed attempt)
- **Action:** wrote a bounds-printing helper. The first run failed because `--limit 0` is not allowed; I changed it to 1 and reran for about 35 parts.
- **Why:** I needed each part's long axis and origin before computing any coordinates.
- **Output:** all 1×N bricks, plates and tiles run along X (turn 90° for vertical runs). Bricks and plates have their origin at the top, and slopes at the underside. The antenna's base is 8 LDU below its origin.
- **Files:**
  - `<session scratchpad>/pbounds.py`: the bounds helper, needed for quick orientation checks, and reused in step 31.

### 18. Check slope direction, antenna and small parts
- **Action:** the helper on 85984, 2569, 32952, 14769, 3941 and 98138, plus a read of the raw `85984.dat`.
- **Why:** I needed to know which way slopes face, and to confirm the 1×1 side-stud filler (32952).
- **Output:** slopes go down toward −Z, which is the front, so the piano keys need no rotation. 32952 matches 22885's height and stud rows, so it fills the half-stud gaps at the wall ends.
- **Files:**
  - `<LDraw library>/parts/85984.dat`: the slope geometry, needed because connector data alone doesn't show which way the face slopes, and read for its face vertices.

### 19. Small-part checks
- **Action:** the helper on 54200, 25269, 3069bp08, 2412b and 3794b, plus the raw `54200.dat` and `25269.dat`.
- **Why:** candidates for the keys and for rounded bezel corners.
- **Output:** chose 54200 for the keys. Rejected the round-corner tile: the square plate under it would show a step.
- **Files:**
  - `<LDraw library>/parts/25269.dat`: the corner-tile geometry, needed to find its rounded corner, and read to decide against it.

### 20. Rotation convention
- **Action:** `./ldraw-agent matrix y 90`, `x 90`, `x -90`, and read `examples/python_api.py`.
- **Why:** to get the exact matrices without hand-deriving signs.
- **Output:** Rx(90) turns a panel built studs-up so its studs face −Z (forward), with its local +Z becoming world up. That is the front-panel transform. Turning it 180° about Y as well gives the rear panel.
- **Files:**
  - [examples/python_api.py](../../../examples/plan-basics/python_api.py): the Python API example, needed for generator conventions, and used for the plan/build pattern.

### 21. Plan schema
- **Action:** printed the placement definition from the schema.
- **Why:** to make sure the generated JSON would validate.
- **Output:** a placement takes `id`, `ref`, `colour`, `at` and an optional `matrix` or `purpose`; position modes are mutually exclusive.
- **Files:**
  - [ldraw_tools/data/plan.schema.json](../../../ldraw_tools/data/plan.schema.json): the plan JSON schema, needed for validity, and read for the placement fields.

---

## Phase C — Revision 1: first full model

### 22. Write the generator
- **Action:** wrote `generate.py`.
- **Why:** about 380 placements on two grids need loops and arithmetic, so code fits better than hand-written JSON.
- **Output:** six sections:
  - Main case: feet, base, six 22885 courses, side walls, back wall with two 30414 courses, lid and top controls.
  - Fascia, built studs-up as a 24 × 12 grid.
  - Rear panel.
  - Three reusable modules: speaker, tweeter, knob.
  - Key arithmetic: the fascia is 40 LDU thick, so it sits exactly flush with the case frame. The back wall's 30414 courses are 5 bricks apart (120 LDU = 6 studs), so their studs line up with the rear panel grid.
- **Files:**
  - [generate.py](generate.original.py): the model source, needed for reproducible geometry, and run to produce the plan.
  - [boombox.plan.json](../boombox.plan.json): the generated plan, the input the builder needs, and passed to `build`/`review`.

### 23. First build and review
- **Action:** `generate.py`, then `./ldraw-agent review output/boombox/boombox.plan.json --outdir output/boombox-review`.
- **Why:** this one command builds, validates, writes the BOM, renders and compares BOMs.
- **Output:** checks passed, 364 parts, exit 0. The only warning was the standard note that some parts need a manual collision review.
- **Files:**
  - [output/boombox-review/](../evidence/review/): the review folder, the instructions' required output, and later replaced by the revision 2 and 3 reviews.

### 24. First visual check
- **Action:** opened `previews/home.png` and `previews/front.png`.
- **Why:** producing an image is not a visual review; it has to be looked at.
- **Output:** it read as a boombox immediately: woofers, deck, tuner, flush fascia. The arch handle looked stepped.
- **Files:**
  - [output/boombox-review/previews/](../evidence/review/previews/): the LeoCAD renders, needed for the visual review, and opened as images.

### 25. Top view and view options
- **Action:** opened `top.png`, and read the `render`/`review` help plus `docs/agent/tooling.md` for view names.
- **Why:** the default review renders only home, front and top.
- **Output:** layout confirmed. Views can be `home front back left right top bottom`.
- **Files:**
  - [docs/agent/tooling.md](../../../docs/agent/reference/cli.md): the tool reference, needed for the view names, and searched with grep.

### 26. Extra views and validation summary
- **Action:** `render … --views back right --outdir output/boombox-scratch-r1`, plus a summary of `validation.json`.
- **Why:** the back and sides need review too, and passing checks alone doesn't say how well parts connect.
- **Output:**
  - **One connected group:** all parts join up when likely connections are counted, and none float.
  - **171 confirmed groups:** many links are only "potential" matches.
  - **719 overlap candidates**, none of them hard overlap errors.
- **Files:**
  - [output/boombox-scratch-r1/](scratch-r1/): revision 1 back and right renders, needed for the side and rear review, and opened in step 29.
  - [output/boombox-review/validation.json](../evidence/review/validation.json): the geometry and connection report, needed for the evidence, and summarised.

### 27. Sort the overlap candidates
- **Action:** `inspect --detail full --limit 2000 --report insp1.json`, then grouped overlaps by part pair and found those with no matching connection, with their depths.
- **Why:** each remaining overlap needs an explanation, not just a pass.
- **Output — overlaps without a connection:**
  - Round parts poke past 20 LDU by 0.0005: a rounding effect, harmless.
  - Floor tiles under the arch: they sit in its open span, harmless.
  - 22885 top studs inside a fascia plate's box by 4 LDU: they are physically apart, harmless.
  - The dish against its upper spacer by 12 LDU: needed investigation.
- **Files:**
  - `<session scratchpad>/insp1.json`: the full revision 1 inspection, needed because the summary report cuts off the overlap list, and processed with Python.

### 28. Investigate the dish/spacer result
- **Action:** printed the overlap and contact records, inspected the speaker module alone (`--section boombox-speaker.ldr`), and read the dish's part file, its subpart and the LDCad connection data.
- **Why:** the checker said the dish connects to the *lower* spacer, which contradicted my coordinates.
- **Output:**
  - **Geometry:** the dish's mounting face sits 8 LDU above its rim, inside the bowl. My coordinates put the upper spacer's studs exactly there, so the placement is correct.
  - **Tool artifact:** the checker measures socket entry from the dish's outer box face (the rim), so it paired the lower spacer instead.
  - **Precedent:** this is the known limitation described in `snot.md`.
  - **Decision:** kept the design and documented the artifact.
- **Files:**
  - `<session scratchpad>/spk.json`: the speaker-only inspection, needed to isolate the contacts, and read for its contact list.
  - `<LDraw library>/parts/44375b.dat` and `.../parts/s/44375s01.dat`: the dish geometry, needed to locate the mounting block and rim, and read as primitive lines.
  - [data/offLibShadow/parts/s/44375s01.dat](../../../data/offLibShadow/parts/s/44375s01.dat): the dish's LDCad connection data, needed to see its socket definitions, and read.

### 29. Review back and side
- **Action:** opened `boombox-scratch-r1/back.png` and `right.png`.
- **Why:** the instructions require checking exposed sides and the rear.
- **Output — three problems:**
  - A row of base studs showed under the rear panel.
  - The sides were plain.
  - The handle looked stepped.
- **Files:** the two PNGs from step 26.

---

## Phase D — Revision 2: handle, rear sill, side lugs, sliders

### 30. Find a better handle
- **Action:**
  1. A raw `jev-rerank` query; it returned only database row paths, so it wasn't useful.
  2. `./ldraw-agent discover search parts` with the Jev engine, for "curved carrying handle…" and "chrome bar handle…".
  3. Keyword searches for arches, curved slopes and handle tiles.
  4. A 12-part board and a contact sheet.
- **Why:** the handle needed a better shape, and I didn't know which part name to look for.
- **Output:** candidates: curved arches, curved slopes and the tile with handle (2432). The board showed that the 2432 handle tile would also work as side strap lugs.
- **Files:**
  - [output/boombox-handles/](handles/): handle candidate renders, needed for visual choice, and stitched into a sheet.
  - `<session scratchpad>/handles.png`: the contact sheet, needed for side-by-side comparison, and opened.

### 31. Measure the handle and lug parts
- **Action:** the connector helper on 6005, 2432 and 11211, and the bounds helper on 61678, 11477, 60479, 3062b, 4070 and 87087, then analysed the raw `11477.dat` geometry.
- **Why:** to confirm heights and which way the curve faces before computing a design.
- **Output:**
  - Rejected 6005: its stud tab sits below its top.
  - New handle: two 3062b round posts, a 60479 1×12 plate across them, a silver plate + tile grip, and 11477 curved ends. 11477 is 16 tall and highest at +Z, so I turned them ±90° to curve away outward.
  - Side lugs: 2432 goes on the side studs of an outward-facing 11211.
- **Files:**
  - `<LDraw library>/parts/11477.dat`: the curved-slope geometry, needed for the curve direction, and parsed.

### 32. Edit the generator
- **Action:** added side-facing matrices for both side lugs; added slider pairs; added rear sill tiles; split side-wall course 8 to take an outward 11211 with a 2432 lug; replaced the arch with the posts-and-bridge handle.
- **Why:** to fix the three revision 1 problems and add a third stud direction (±X).
- **Output:** the updated source.
- **Files:**
  - [generate.py](generate.original.py): edited in place, and run in step 33.

### 33. Rebuild and review
- **Action:** `generate.py`, then `review … --force --views home front back right`.
- **Why:** to recheck everything after the source change.
- **Output:** passed, 388 parts, exit 0.
- **Files:**
  - [output/boombox-review/](../evidence/review/): the revision 2 review, replacing the earlier one.

### 34. Visual check
- **Action:** opened `home`, `front`, `back` and `right`.
- **Why:** to confirm the fixes visually.
- **Output:** the handle now has the classic rounded shape, the rear stud row is covered, and the lugs are visible on both sides.
- **Files:** [output/boombox-review/previews/](../evidence/review/previews/).

### 35. Close-up of the fascia and second overlap pass
- **Action:**
  1. `render --section boombox-fascia.ldr --colour 0 --views home top --outdir output/boombox-scratch-fascia`.
  2. `inspect --detail full --limit 3000 --report insp2.json`, regrouping overlaps without a connection.
- **Why:** full-model renders are too small to judge the panel details, and the new parts needed an overlap check.
- **Output:** one connected group and 185 confirmed groups. Only two unexplained-at-first overlap types remain deeper than 0.001 LDU: the dish/spacer artifact and the 22885 top-stud zone, both explained earlier.
- **Files:**
  - [output/boombox-scratch-fascia/](scratch-fascia/): fascia-only renders (revision 2), needed for detail review, and opened in step 36.
  - `<session scratchpad>/insp2.json`: the revision 2 full inspection, needed to recheck overlaps, and processed with Python.

### 36. Detail review
- **Action:** opened the fascia `home.png` and `top.png`.
- **Why:** to judge the small parts properly.
- **Output — two problems:**
  - The tape counter was a blank black block.
  - The top band had no central accent.
- **Files:** [output/boombox-scratch-fascia/](scratch-fascia/).

---

## Phase E — Revision 3 and the hidden structure

### 37. Diagnose the blank counter
- **Action:** colour lookups (Medium Azure, Lime, Bright Green, Dark Azure), then counted the colour codes used inside `3069bp08.dat`.
- **Why:** to find out why the printed digits didn't show.
- **Output:** the print uses only black and the base colour. The digits are the base colour, so on a black tile they vanish. I chose Medium Azure 322 for a glowing-display look.
- **Files:**
  - `<LDraw library>/parts/3069bp08.dat`: the printed tile, needed to see its print colours, and its colour codes were counted.

### 38. Edit the generator
- **Action:** added a `DISPLAY = 322` colour for the counter, and a chrome 1×4 nameplate on a 1×4 brick in the top band.
- **Why:** to fix both detail problems.
- **Output:** the updated source.
- **Files:** [generate.py](generate.original.py).

### 39. Final build and review
- **Action:** `generate.py`, then `review … --force --views home front back left right top bottom`.
- **Why:** this is the last source change, so the instructions require a fresh full review.
- **Output:** checks passed, 392 parts, exit 0. Validation, BOM, render and BOM comparison all passed.
- **Files:**
  - [output/boombox-review/review.json](../evidence/review/review.json): the stage and exit summary, needed as proof, and read.
  - [output/boombox-review/model.mpd](../evidence/review/model.mpd): the frozen copy of the model that was reviewed, needed so the rendered and checked bytes are the same, and compared in step 47.

### 40. Final visual check
- **Action:** opened `front.png`, `bottom.png` and `left.png`.
- **Why:** to confirm the fixes, and to check the underside and the other side.
- **Output:** the counter reads "10:21" in azure. Underside: four feet and staggered base plates. The left lug matches the right.
- **Files:** [output/boombox-review/previews/](../evidence/review/previews/).

### 41. Inspect the hidden SNOT core
- **Action:** `manual prepare output/boombox-review/model.mpd --section boombox.ldr --outdir output/boombox-steps --views home back`, then opened `manual/00/step-010-home.png` and `step-010-back.png`.
- **Why:** the instructions say hidden connections need build-step views. The panels cover the side-stud walls.
- **Output:** before the fascia goes on, the 22885 wall shows its full forward stud grid (288 studs). The back wall shows exactly two rows of 30414 studs, at rear-panel rows 1 and 7. This confirms the grid arithmetic visually.
- **Files:**
  - [output/boombox-steps/](steps/): step-by-step renders of the main assembly, needed to see the covered interfaces, and the step 10 images were opened.

### 42. BOM summary
- **Action:** read `bom.json` and `bom-comparison.json`.
- **Why:** to report part counts and confirm LeoCAD agrees.
- **Output:** 392 parts, 44 distinct part types, 68 part/colour rows. The Python and LeoCAD counts match. Most-used parts: 22885 (69) and 2×4 tile 87079 (41).
- **Files:**
  - [output/boombox-review/bom.json](../evidence/review/bom.json): the Python BOM, the required inventory, and summarised.
  - [output/boombox-review/bom-comparison.json](../evidence/review/bom-comparison.json): the Python vs LeoCAD comparison, needed as an independent count, and checked (`matches: true`).

### 43. Final top view
- **Action:** opened `top.png`.
- **Why:** to check the lid layout one last time.
- **Output:** handle centred, keys at the front edge, aerial at the rear right, lugs on both sides.
- **Files:** [output/boombox-review/previews/top.png](../evidence/review/previews/top.png).

---

## Phase F — Delivery

### 44. Write the design brief
- **Action:** wrote `design-brief.md`.
- **Why:** the instructions require a brief kept beside the source.
- **Output:** identity, silhouette and dimensions, palette roles, focal hierarchy, depth levels, the module and interface table, how the two stud grids line up, build order, and discovery notes.
- **Files:**
  - [design-brief.md](../design-brief.md): the design record, required at delivery, and linked in the final answer.

### 45. Re-check Jev
- **Action:** reran the Jev check, printing the result count and `api_calls`.
- **Why:** the brief claims Jev was available; the guide says that claim needs `api_calls > 0`, which I hadn't confirmed in step 11.
- **Output:** one result, `api_calls = 1`. Claim confirmed.
- **Files:** [data/ldraw-info.db](../../../data/ldraw-info.db).

### 46. Write the visual review
- **Action:** wrote `visual-review.md`.
- **Why:** the instructions require recording which images were opened, the problems found and the changes made.
- **Output:** a log per revision, plus the automatic evidence and its limits: the dish artifact, how overlaps were sorted, and unproven physical points.
- **Files:**
  - [visual-review.md](visual-review.md): the review record, required at delivery, and linked in the final answer.

### 47. Build the editable MPD and check it matches
- **Action:** `./ldraw-agent build output/boombox/boombox.plan.json --force`, then `shasum -a 256` of the built MPD and the review's `model.mpd`, then listed the final folders.
- **Why:** the deliverable is an editable `.mpd`, and it must be exactly the model that was reviewed.
- **Output:** both files have the same hash, `0f7d917a…`. The review is still checks passed, 392 parts, exit 0.
- **Files:**
  - [boombox.mpd](../boombox.mpd): the final editable model, the main deliverable, and the one to open in LeoCAD or LDCad.

---

## Caveats when inspecting files
- [output/boombox-scratch-r1/](scratch-r1/) shows revision 1 and [output/boombox-scratch-fascia/](scratch-fascia/) shows revision 2. The `output/boombox-review/model.mpd` they were rendered from has since been overwritten by later `--force` reviews. The current `model.mpd` is revision 3.
- The helper scripts (`pinfo.py`, `pbounds.py`), contact sheets (`shortlist.png`, `handles.png`) and inspection dumps (`insp1.json`, `insp2.json`, `spk.json`) live only in the session scratchpad, `<session scratchpad>/`, which may be removed.
- The source of truth is [generate.py](generate.original.py). Running it again rewrites [boombox.plan.json](../boombox.plan.json), and `build`/`review` then reproduce everything else.
