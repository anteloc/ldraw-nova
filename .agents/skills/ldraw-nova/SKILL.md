---
name: ldraw-nova
description: 'Builds LEGO models as LDraw MPD files with the ldraw-nova toolkit (./ldraw-agent): find a construction in the knowledge base, write a JSON plan of named placements, build and check it, review renders and MuJoCo interference and hold checks, then finalize and deliver ai-NAME.mpd with timing metrics and visual evidence. Covers the golden rules, the end-to-end workflow, setup (./ldraw-agent doctor, ./setup.sh on macOS, Linux and WSL2, LDRAW_DIR), LDraw basics (-Y up, 20 LDU stud, 24 LDU brick, 8 LDU plate, colours 16 and 24), the default SNOT construction, the mandatory silhouette pass for vehicles, and the three mandatory deliverables (timings in seconds and hh:mm:ss, xray mosaics and views, ai-NAME.mpd with [AI-GENERATED] title, Author, CC-BY-NC licence and AI keywords). Use when asked to build, design or model anything in LEGO or LDraw in this repository, or before running any ./ldraw-agent command.'
---

# ldraw-nova: build LEGO models as LDraw MPD files

ldraw-nova builds LEGO models from JSON plans with `./ldraw-agent`. You choose the subject, the parts and what connects to what; the tool computes positions from the parts' real studs and sockets and checks what you built. Run every command from the repository root.

## Golden rules (mandatory)

- **"Works" beats everything else.**
- **KISS:** simple, not simplistic. **Do not reinvent the wheel:** follow best practices; ask for guidance if in doubt.
- Make code and docs intuitive: familiar, simple, idiomatic, lean.
- Code documents itself; add comments for agents only when required. Tailor documentation to its audience (human coders or agents).

## Setup

You install **LeoCAD** yourself first (from [leocad.org](https://www.leocad.org/)); setup never installs it. Then:

```sh
./ldraw-agent doctor    # once per task; reports missing tools
./setup.sh --check      # checks and lists what would be installed; changes nothing
./setup.sh              # asks, then installs
./setup.sh --yes        # answers yes to every question (unattended)
```

- `./setup.sh` runs `scripts/setup-macos.sh`, `scripts/setup-linux.sh` or `scripts/setup-win-wsl.sh` (Windows inside WSL2), then the shared `scripts/setup-core.sh`. It installs pinned tools into this checkout (uv tool layout); no shell profile or global install changes.
- It installs: `bin/uv`, `bin/ldraw-xray`, `bin/jev-rerank`, `bin/ldraw-annotator`, `bin/lsynth` (plus its Python integration in `.venv/`), `bin/ldraw-mujoco`, `bin/bun`, `bin/mpd2glb.mjs`, the model selector viewer, the official LDraw library in `data/ldraw/`, and `.venv/`.
- When LeoCAD is found, setup ends with a test render through `./ldraw-agent cad-check`. If it fails, setup exits 1; fix LeoCAD and rerun `./setup.sh --check`.
- Linux and WSL2 renders need an X display: WSLg provides one; on a headless machine start Xvfb (`Xvfb :99 -screen 0 1920x1080x24 & export DISPLAY=:99`). Black renders in WSL2: `export LIBGL_ALWAYS_SOFTWARE=1`.

Set these in the shell that launches agents (setup prints them with absolute paths):

```sh
export LDRAW_DIR="$PWD/data/ldraw"
export LDRAWDIR="$LDRAW_DIR"
export LDRAW_XRAY_CACHE="$PWD/.cache/ldraw-xray"
export LDRAW_ANNOTATOR_DB="$PWD/data/ldraw-info.db"
# export LEOCAD=/absolute/path/to/LeoCAD   # only if not in the default places
# export TYPESAFE_API_KEY=...              # optional, for Jev semantic search; never commit or print it
```

- Do not add all of `bin/` to `PATH`. Invoke tools as `bin/ldraw-xray`, `bin/ldraw-mujoco`, `bin/lsynth`, etc.
- Library precedence: `--library`, `LDRAW_DIR`, `LDRAWDIR`, then `data/ldraw`. Nova uses `data/offLibShadow` connector shadows automatically; xray needs `--shadow data/offLibShadow` for the same shadows.
- Local knowledge search and `discover search --engine fts` work without `TYPESAFE_API_KEY`. Nothing in setup makes paid model calls.

## Build a model

1. **Brief and timing.** Start recording stage timings before planning ([review-and-deliver](review-and-deliver/SKILL.md)). Write down subject, scale, silhouette, required features, palette and delivered poses. Run `./ldraw-agent doctor` once; if it reports missing tools, run `./setup.sh`.
2. **Find a construction** for each role the brief needs, and read the best result ([find-constructions-and-parts](find-constructions-and-parts/SKILL.md)):

   ```sh
   ./ldraw-agent knowledge search 'side stud panel'
   ./ldraw-agent knowledge show ID
   ```

   Adapt a lesson's principle to your subject; do not copy a whole example. Look up parts for specific needs, not to design piece by piece.
3. **Write the plan** in `output/TASK/model.plan.json`, or a `generate.py` that writes it ([write-plans](write-plans/SKILL.md)). **Build sideways (SNOT) by default** ([snot-construction](snot-construction/SKILL.md)). For a Technic brief (beams, pins, axles, gears or mechanisms) use [technic](technic/SKILL.md) instead. A construction preference stated in the brief overrides this default.
4. **Build and fix:**

   ```sh
   ./ldraw-agent build output/TASK/model.plan.json --output output/TASK/ai-NAME.mpd
   ./ldraw-agent review output/TASK/model.plan.json --outdir output/TASK/review --draft
   ```

   `build` prints errors with the placements they concern, warnings grouped by code, and the next step. A failing build leaves `ai-NAME.draft.mpd`; `review --draft` renders it. Fix the first error and rebuild ([fix-build-errors](fix-build-errors/SKILL.md)).
5. **Review** with the same command once `build` passes (`--draft` only matters while checks fail). Open the previews, compare them with the brief, and look closely at every placement a warning names.
   - Every geometry iteration: `review PLAN --no-render` for fast MuJoCo interference checks. After mounting a section, check its parent too.
   - Stability doubts: `review PLAN --mujoco`. On a failed hold, open the reported xray mosaic and close-ups, locate the moving copies, repair the plan and rerun.
   - Design lint: each successful build reports it. Review its findings after structural changes and before finalizing. Evaluate well-supported and conditional suggestions in context; apply worthwhile edits to the plan or generator, then rebuild and review. Keep pairs that preserve a visible seam, strength, assembly order or motion, and note the placements and reason. Check lint coverage; `build --report FILE` has every candidate and its evidence. A finished model can retain findings ([review-and-deliver](review-and-deliver/SKILL.md#review-lint-suggestions)).
6. **Soften vehicle silhouettes** (mandatory for every car, truck, plane, spacecraft, ship…): where the subject is rounded, replace blocky straight-edged bricks with curves mounted by SNOT ([vehicles](design-models/vehicles/SKILL.md)).
7. **Finalize and deliver.** Run `finalize`, then `review output/TASK/ai-NAME.mpd --final`. Require a passing whole-model hold, open all seven final views, and deliver only the three mandatory items below ([review-and-deliver](review-and-deliver/SKILL.md)).

When iterating: build the smallest uncertain interface first; use `review --section NAME` for a local dependency closure. After two unsuccessful local corrections, inspect the isolated interface and change the approach or the available space. A section check excludes parent and sibling interactions, so finish with a whole-model review, including hidden joins and the underside.

## A complete small example

Save as `output/stack.plan.json`:

```json
{
  "version": 1,
  "author": "Your name",
  "sections": [{
    "name": "stack.ldr",
    "description": "A blue plate on a red brick",
    "steps": [
      [{"id": "base", "ref": "3003.dat", "colour": 4, "at": [0, 0, 0]}],
      [{"id": "top", "ref": "3022.dat", "colour": 1, "on": "base"}]
    ]
  }]
}
```

```sh
./ldraw-agent build output/stack.plan.json
./ldraw-agent review output/stack.plan.json
```

- `build` writes `output/stack.mpd` (or `output/stack.draft.mpd` on failure, keeping any earlier `stack.mpd`). `review` puts checks, a frozen model copy, BOMs and previews in `output/stack-review/`; an unchanged plan reuses its bundle. `--output` / `--outdir` override the defaults.
- The plate's body is 8 LDU high, so `on` puts its origin at Y=-8; it does not add stud height. For parts outside the curated stacking profiles, and for any sideways part, use a connector seat: `"on": {"to": "base", "face": "-Y", "stud": 0}`.
- Use named placement IDs. `controls/pump` selects a part through its parent placement; repeated IDs expand to `id-0`, `id-1`. Paths are relative to the declaring plan. A whole-module path does not identify one mating part.

## LDraw facts

- **-Y is up.** A stud is 20 LDU wide; a brick body is 24 LDU tall, a plate body 8.
- Most parts have their origin at the top of the body, centred. `./ldraw-agent part CODE` states where it is and lists the studs and sockets on each face.
- Stack by body height, never by bounding box: bounds include the studs.
- Use proper rotations only; never scale or mirror a part. `orient` and `on` produce rotations for you.
- Colour 16 takes the colour of the placement above it, so an ancestor must set a real colour. Colour 24 is for edges only.
- Never read library `.dat` files; `part`, `search parts` and `dimensions` answer part questions.

## Mandatory deliverables

Deliver exactly these three for each model, in the model's own directory:

1. **Metrics:** total generation time and the time of every stage (planning, research, authoring, tooling execution, validation, repair, rendering, visual review, finalization). Give every duration in seconds and as `hh:mm:ss`, e.g. `4523 s (01:15:23)`. Include agent/model thinking time where telemetry exposes it; mark unavailable measurements explicitly and never invent them.
2. **Visual evidence:** every xray board's `xray/<board>/mosaic.png`, plus stills and previews from different perspectives. Open the images before delivery.
3. **Generated model:** `ai-NAME.mpd`, named after the subject: `ai-` plus lowercase words joined by hyphens (`ai-wanderer.mpd`, `ai-ford-mustang.mpd`); `finalize` refuses other names.
   - Prefix the root section's `description` with `[AI-GENERATED] ` exactly once.
   - In the main model and every AI-generated submodel header: `0 Author:` with the name and version of every contributing agent/model; `0 !LICENSE CC-BY-NC` immediately followed by `0 Allows sharing and adapting for noncommercial purposes only, with attribution to the AI that authored the current model.`; and `0 !KEYWORDS AI, AI-generated`.
   - Preserve attribution and licences in imported third-party sections.

Plans, generators, logs, manifests, BOMs, check reports and review bundles are internal working files, not deliverables. No `.blend`, `.glb`, videos, source packages or README handoffs unless the user asks.

## Commands

| Command | Use |
|---|---|
| `knowledge search QUERY`, `knowledge show ID` | find and read construction lessons and guide sections |
| `search parts 'slope 45 2 x 2'` | find part numbers by description |
| `part CODE` | origin, body size, studs and sockets by face |
| `build PLAN` | build and check; `--quiet` prints one line, `--report FILE` saves the complete report |
| `review PLAN --outdir DIR` | build, check, render previews and compare BOMs; `--draft` renders a failing model |
| `colours QUERY` | colour codes by name |

Every command and flag: [reference](reference/SKILL.md).

## Which subskill for which task

| Task | Skill |
|---|---|
| Write or edit a plan, place parts, large models in modules | [write-plans](write-plans/SKILL.md) |
| Default sideways construction, panels on side studs | [snot-construction](snot-construction/SKILL.md) |
| Beams, pins, axles, gears, mechanisms | [technic](technic/SKILL.md) |
| Hoses, cables, chains, treads | [flexible-parts](flexible-parts/SKILL.md) |
| Vehicles, spacecraft, aircraft, buildings, animals | [design-models](design-models/SKILL.md) |
| Find a lesson, a real-set reference or a part number | [find-constructions-and-parts](find-constructions-and-parts/SKILL.md) |
| A build error or warning | [fix-build-errors](fix-build-errors/SKILL.md) |
| Review renders, xray, MuJoCo hold, finalize and deliver | [review-and-deliver](review-and-deliver/SKILL.md) |
| Command options, output contracts, LDraw format, connectors | [reference](reference/SKILL.md) |

## Subskills

Read the one that matches your task:

- [write-plans](write-plans/SKILL.md): Writes model.plan.json, or a generate.py that writes it: sections of named placements, seating a part on another part's studs or sockets with on, turning it with orient, explicit positions and rotations, colour inheritance, repeat, mirror, includes, anchors and module contracts, the Python builder, snapping, and the construction recipes in examples/recipes. Also covers composing a large model from inspected modules (local origin, envelope, mating parts, review at detail, module and scene scale). Use when writing or editing a plan, placing or stacking parts, organising sections and submodels, reusing a recipe, or splitting a large model into modules.
- [snot-construction](snot-construction/SKILL.md): Builds sideways (SNOT, studs not on top), the default construction: choose a support with side studs (bricks with studs on the side, brackets, headlight bricks), seat parts on its side studs, build surfaces as flat modules and turn them onto the support, hang parts underneath, and the measured interfaces and offsets of side-stud bricks, brackets, clips, plates, tiles and slopes. Worked references: the Tropical Parrot head core and the boombox panels on a supported shell. Use when building any model sideways, mounting panels, skins or details on side studs, angling a detail around a stud, or when a SNOT part does not seat.
- [technic](technic/SKILL.md): Builds Technic models (beams, liftarms, pins, axles, bushes, gears, wheels) by naming ports instead of coordinates: frame first, then shafts, gears and links, wheels, body. Covers finding parts and their ports (hole-N, grip-N, shaft; ./ldraw-agent part, technic catalog), placing by port, automatic pin insertion, dimensions, what the build checks (technic.* codes), declaring what should move with a mechanism contract, mounting a body on the skeleton, choosing a construction by function, and the Technic construction studies transferred from ldraw-mecha (Chiron W16, Defender drivetrain and suspension). Use for any brief with beams, pins, axles, gears or mechanisms, instead of the SNOT default.
- [flexible-parts](flexible-parts/SKILL.md): Builds mounted flexible parts with LSynth: hoses between real fittings, chains and treads wrapped on mounted wheels, cables, flex placements and their fields, route kinds, diagnostics and local repairs, coverage of the checks, and generated flexible assets, with worked references (flex basics, pneumatic press with three fitted hoses, retained chain drive, workshop machine). Use when a model needs a hose, pneumatic tube, cable, chain, tread or band, or when a flex placement fails or looks wrong.
- [design-models](design-models/SKILL.md): Designs recognizable, varied models: start from the silhouette and defining parts, choose dedicated parts before substitutes, build from the inside out, review renders and make a design revision, plus short notes for architecture, animals, objects and interiors. Use when designing any model's look and construction strategy, before choosing a subject-specific skill.
- [find-constructions-and-parts](find-constructions-and-parts/SKILL.md): Finds constructions and parts: knowledge search and show, examples by family, reviewed real-set submodels, raw-source discovery (discover search with Jev or FTS ranking), comparing images and dimensions, reuse versus adaptation, keeping occurrence identity, and answering a specific part question by SQL, regex, lexical or semantic search and categories (search parts, part, dimensions). Use when looking for how to build a feature, a reference in real sets, or the right part number for a need.
- [fix-build-errors](fix-build-errors/SKILL.md): Acts on build diagnostics: what each check covers, error and warning codes, repairs by diagnostic, appearance checks, and how to interpret geometry reports honestly. Use when ./ldraw-agent build fails or warns, or when a check result needs explaining.
- [review-and-deliver](review-and-deliver/SKILL.md): Reviews and delivers a model: review PLAN with --draft, --no-render, --mujoco and --final, looking at previews and every placement a warning names, inspecting with ldraw-xray boards and mosaics, reading source steps, recording scoped conclusions, then finalize, timing every stage in seconds and hh:mm:ss, MPD metadata ([AI-GENERATED] title, Author, CC-BY-NC licence, keywords) and the final verification of the delivered bytes. Use after build passes, when reviewing renders, and before delivering any model.
- [reference](reference/SKILL.md): Reference for every ./ldraw-agent command and output contract, the LDraw format, and connector evidence and snapping. Use when looking up a command's options, an output file's contract, an LDraw record or transform rule, or how connectors are discovered and snapped.

## Source docs

Verbatim copies, for details not covered above:

- [AGENTS.md](references/AGENTS.md)
- [docs/setup.md](references/docs-setup.md)
- [docs/agent/guides/build-model.md](references/docs-agent-guides-build-model.md)
