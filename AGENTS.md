# Working in ldraw-nova

Build LEGO models as LDraw MPD files from JSON plans with `./ldraw-agent`. You choose the subject, the parts and what connects to what; the tool computes positions from the parts' real studs and sockets and checks what you built. Run commands from the repository root.

## Golden Rules (MANDATORY)

Always honour these when coding, documenting and, in general, on everything you will be producing here:

- **MAIN RULE: "works" beats everything else!**
- **KISS:** keep things simple, but not simplistic!
- **DO NOT reinvent the wheel!**
    - Follow **best practices**, in all analysis, design, implementation, testing and documenting.
    - **Ask** for **guidance** if in doubt.
- Make coding and documentation **intuitive:**
    - So **familiar** it's easy to **learn**.
    - So **simple** it's easy to **understand**.
    - So **idiomatic** it shows **how it's done**.
    - So **lean** there is **just what's needed**, no more no less.
- **Annotated for agents to follow:** code should be its own documentation as much as possible, add comments for agents only when required.
- **Documentation** should be tailored to its audience, be it either **human coders** or **agents**, so **adapt your writing style** accordingly.

## Build a model

1. **Brief and timing.** Record [stage timings](docs/agent/cards/review.md#deliver) from the start. Write down the subject, scale, silhouette, required features and palette. For a building, or when a draft is wanted, [sketch it and show the sketch](docs/agent/cards/design.md) first. Run `./ldraw-agent doctor` once; if it reports missing tools, run `./setup.sh`.
2. **Find a construction** for each role the brief needs, and read the best result:

   ```sh
   ./ldraw-agent knowledge search 'side stud panel'
   ./ldraw-agent knowledge show ID
   ```

   Adapt a lesson's principle to your subject; do not copy a whole example. For a building, use the finished [building pieces](examples/pieces/README.md) too. Look up parts for specific needs, not to design piece by piece. Never take examples from `output/`: it holds other tasks' unfinished work. The one exception is a model the brief names to improve or vary: [change that model](docs/agent/guides/change-models.md).
3. **Write the plan** in `output/TASK/model.plan.json`, or a `generate.py` that writes it. Read the [plan card](docs/agent/cards/plan.md). Build sideways (SNOT) by default: read the [SNOT card](docs/agent/cards/snot.md). For a Technic brief (beams, pins, axles, gears or mechanisms) read the [Technic card](docs/agent/cards/technic.md) instead. A construction preference stated in the brief overrides this default.
4. **Build and fix:**

   ```sh
   ./ldraw-agent build output/TASK/model.plan.json --output output/TASK/ai-NAME.mpd
   ./ldraw-agent review output/TASK/model.plan.json --outdir output/TASK/review --draft
   ```

   `ai-NAME.mpd` names the model after its subject: `ai-` plus lowercase words joined by hyphens, e.g. `ai-ford-mustang.mpd`. A failing build leaves `ai-NAME.draft.mpd`; `review --draft` renders it so you can see the problem. For a failed build, fix the first error using the [checks card](docs/agent/cards/checks.md) and rebuild.
5. **Review** with the same command once `build` passes; `--draft` only matters while checks fail. Open the previews and compare them with the brief, and look closely at every placement a warning names. The [review card](docs/agent/cards/review.md) explains how.
   Every geometry iteration uses `review PLAN --no-render` for fast MuJoCo interference checks. After mounting a section, check its parent as well. For stability doubts use `review PLAN --mujoco`. On a failed hold, open the reported xray mosaic and close-ups to locate the moving copies, then repair the plan and rerun.
   Each successful build estimates part savings. After structural changes and before finalizing, check coverage and read `lint.optimization.recommended` in `build --report FILE`. Review the selected runs, their seam visibility and per-copy caveats. Apply worthwhile edits to the plan or generator, rebuild and compare renders. Repeat while useful. Keep intentional seams, strength, assembly order and motion. Note retained placements and reasons. A finished model can retain findings.
6. **Soften vehicle silhouettes (mandatory for every vehicle: car, truck, plane, spacecraft, ship…).** Inspect the outline; where the subject is rounded, replace blocky straight-edged bricks with curves mounted by SNOT: [silhouette pass](docs/agent/guides/design-models.md#soften-blocky-vehicle-silhouettes).
7. **Finalize and deliver.** Run `finalize`, `review output/TASK/ai-NAME.mpd --final`, then `schematics output/TASK/ai-NAME.mpd`. Require a passing whole-model hold, open all seven final views and every schematic, and deliver only the four mandatory items below for each model. Follow the [review card](docs/agent/cards/review.md#deliver) to finalize metadata, check the exact delivered bytes and link every required artifact.

## Mandatory model deliverables

- **Metrics:** total generation time and timing for every stage, including planning, research, authoring, tooling execution, validation, repair, rendering, visual review and finalization. Give every duration in seconds and as `hh:mm:ss`, e.g. `4523 s (01:15:23)`. Include agent/model thinking time where telemetry exposes it; explicitly mark unavailable measurements and never invent them.
- **Visual evidence:** every xray board's `xray/<board>/mosaic.png`, plus stills and previews from different perspectives. Open the images before delivery.
- **Generated model:** `ai-NAME.mpd`, named after the model with the `ai-` prefix (`ai-wanderer.mpd`, `ai-ford-mustang.mpd`, `ai-mecha-invader.mpd`); `finalize` refuses other names. Prefix the internal main-model title (the root section's `description`) with `[AI-GENERATED] ` exactly once. In the main model and every AI-generated submodel's header, include `0 Author:` with the name and version of every contributing agent/model, `0 !LICENSE CC-BY-NC`, immediately followed by `0 Allows sharing and adapting for noncommercial purposes only, with attribution to the AI that authored the current model.`, and `0 !KEYWORDS AI, AI-generated`. Preserve attribution and licences in imported third-party sections.
- **Schematics:** every drawing script in `schematics/` and its PNG image, drawn from the finalized model. They let a later agent study, improve or vary it.

Plans, generators, logs, manifests, BOMs, check reports and review bundles are internal working files, not additional user deliverables. Do not produce extra exports or deliverables unless the user requests them: no `.blend`, `.glb`, videos, source packages or README handoffs by default. Each model gets its own directory.

## LDraw facts

- The front of a model faces -Z: put the entrance, the face or the nose on its lowest-Z side. The `front` view shows that side, `back` shows +Z and `right` shows +X.
- -Y is up. A stud is 20 LDU wide; a brick body is 24 LDU tall and a plate body 8.
- Most parts have their origin at the top of the body, centred; `part CODE` states where it is.
- Stack by body height, never by bounding box: bounds include the studs.
- Use proper rotations only; never scale or mirror a part. `orient` and `on` produce rotations for you.
- Colour 16 takes the colour of the placement above it, so an ancestor must set a real colour. Colour 24 is for edges only.

## Commands

| Command | Use |
|---|---|
| `knowledge search QUERY`, `knowledge show ID` | find and read construction lessons and guide sections |
| `search parts 'slope 45 2 x 2'` | find parts by name, size or what they do (`side studs`, `smooth top`, `clip`). Choose results marked `shelf` first, then `reserve`; [the parts shelf](docs/agent/reference/parts-shelf.md) pictures the shelf by job |
| `part CODE` | origin, body size, studs and sockets by face; several codes give one line each |
| `build PLAN` | build and check; `--quiet` prints one line, `--report FILE` saves the complete report |
| `lint PLAN` | inspect suggested part savings, seams and per-copy evidence |
| `review PLAN --outdir DIR` | build, check, render previews and compare BOMs; `--draft` renders a failing model |
| `schematics MODEL` | draw a built model's views, cuts and submodels: x2cad scripts and PNG images |
| `colours QUERY` | colour codes by name |

Never read library `.dat` files; `part`, `search parts` and `dimensions` answer part questions.

## Guides for specific subjects

Use these only when the brief needs them:

| Subject | Guide |
|---|---|
| Vehicles, spacecraft, buildings, animals | [Design models](docs/agent/guides/design-models.md) |
| Angled walls, round towers, rings, balls, patterns | [Advanced techniques](docs/agent/guides/advanced-techniques.md) |
| Aircraft | [Aircraft](docs/agent/guides/aircraft.md) |
| Technic frames and mechanisms | [Technic card](docs/agent/cards/technic.md), then [Technic guide](docs/agent/guides/technic.md) for construction patterns |
| Hoses, cables, chains and treads | [Flex authoring](docs/agent/guides/flex.md) |
| Improving or varying an existing model | [Change a model](docs/agent/guides/change-models.md) |
| Large models in modules | [Compose modules](docs/agent/guides/compose-modules.md) |
| Parts by role or appearance | [Part information](docs/agent/guides/part-information.md) |
| Learning from real sets | [Find references](docs/agent/guides/find-references.md), [xray](docs/agent/guides/xray.md) |
| Every plan field and command | [Plans](docs/agent/reference/plans.md), [commands](docs/agent/reference/commands.md), [CLI contracts](docs/agent/reference/cli.md), [SNOT interfaces](docs/agent/reference/snot-interfaces.md) |

## Changing the toolkit or knowledge base

See [docs/maintainers](docs/maintainers/README.md). Changes are judged by the [benchmark](bench/README.md) of what agents build, not by passing tests alone.

Do not edit the root `README.md` unless the user asks you to. It is the user's own entry point for the repository; if a change seems to call for it, ask the user before editing it, and put setup and agent documentation in `docs/` instead.
