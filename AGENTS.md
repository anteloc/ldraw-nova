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
- **README.md** landing doc at the repo root:
   - Should **always** be tailored for **human coders**, not for **agents**.
   - Should **never** be edited by agents **unless** stated otherwise.
   - Should be **up to the point**.
   - Should be **didactical**, as if **explained** by a **very experienced coder**.
- **Favor installing** well-known, battle-tested **python packages** vs implementing ad-hoc solutions for common scenarios.

## Modelling rules (MANDATORY)

- **Build with SNOT and [advanced techniques](docs/agent/guides/advanced-techniques.md), always,** unless the user asks for something else, directly or indirectly: "a simple car", "a bricks-only house".
- **Design before you build.** A design is a set of LEGO schematics drawn with x2cad; the [design card](docs/agent/cards/design.md) shows how.
    - **With a plan:** when you plan the work on a new model, the plan always has a design phase before the build phase.
    - **Without a plan:** ask the user whether to make a design before building.
    - **With a photo:** ask the user whether to make a design for it. Ask for every new photo, even in the middle of the build.
- **Refine the design with the user:** show draft after draft until they approve it.
- **Be quick with drafts and changes.** Do not overthink them or aim for perfection: the user inspects each one and tells you what to change.
- **A design may have flaws,** such as collisions and floating parts: the build corrects them, so the model need not match its design. Fix at once only what is very obvious and very quick to fix.
- **Draw the finished model too:** its schematics are a mandatory deliverable.

## Talk to the user (MANDATORY)

- **Delivering beats everything else:** a finished model with a known flaw beats a perfect one that never arrives.
- **Never go silent.** Before each step, write a one-line message in plain English for an experienced coder: what you just found or finished, what comes next and, if it takes over a minute, roughly how long. A tool call's description is not a message.
- **Show pictures of the work:** paste the `tell_user` line of every `review` into the chat: it holds the pictures. Add other renders and xray boards you open, or links if images cannot be shown. No x2cad pictures, except design drafts to approve.
- **End with the results card,** exactly as `deliver` prints it. Above it, a few sentences at most: changes from the design, and open problems.

## Build a model

1. **Brief and timing.** Record [stage timings](docs/agent/cards/review.md#timing) from your first action, planning included. Write down the subject, scale, silhouette, required features and palette. Settle the design first. Run `./ldraw-agent doctor` once; if it reports missing tools, run `./setup.sh`.
2. **Find a construction** for each role the brief needs, and read the best result:

   ```sh
   ./ldraw-agent knowledge search 'side stud panel'
   ./ldraw-agent knowledge show ID
   ```

   Adapt a lesson's principle to your subject; do not copy a whole example. For a building, use the finished [building pieces](examples/pieces/README.md) too. Look up parts for specific needs, not to design piece by piece. Never take examples from `output/`: it holds other tasks' unfinished work. The one exception is a model the brief names to improve or vary: [change that model](docs/agent/guides/change-models.md).
3. **Write the plan** in `output/TASK/model.plan.json`, or a `generate.py` that writes it. Read the [plan card](docs/agent/cards/plan.md). For SNOT, read the [SNOT card](docs/agent/cards/snot.md). For a Technic brief (beams, pins, axles, gears or mechanisms) read the [Technic card](docs/agent/cards/technic.md) instead.
4. **Build and fix:**

   ```sh
   ./ldraw-agent build output/TASK/model.plan.json --output output/TASK/ai-NAME.mpd
   ./ldraw-agent review output/TASK/model.plan.json --outdir output/TASK/review --draft
   ```

   Name the model after its subject: `ai-` plus lowercase words joined by hyphens, e.g. `ai-ford-mustang.mpd`; `finalize` refuses other names. A failing build leaves `ai-NAME.draft.mpd`, which `review --draft` renders: fix the first error using the [checks card](docs/agent/cards/checks.md) and rebuild.
5. **Review** with the same command once `build` passes. Open the previews, compare them with the brief, and look closely at every placement a warning names. The [review card](docs/agent/cards/review.md) explains how.
   - After every change of geometry, run `review PLAN --no-render`: a fast check for parts that clash. After mounting a section, check its parent too.
   - When support or balance is in doubt, run `review PLAN --mujoco`.
   - After structural changes and before finalizing, work through the [suggested part savings](docs/agent/cards/review.md#review-lint-suggestions).
6. **Soften vehicle silhouettes (mandatory for every car, truck, plane, spacecraft, ship…).** Inspect the outline; where the subject is rounded, replace blocky straight-edged bricks with curves, mounted by SNOT: [silhouette pass](docs/agent/guides/design-models.md#soften-blocky-vehicle-silhouettes).
7. **Finalize and deliver** as the [review card](docs/agent/cards/review.md#deliver) describes: run `finalize MODEL`, `review MODEL --final` and `schematics MODEL`, write `metrics.md`, then run `deliver MODEL`. The whole model must pass the hold check. Look at all seven final views and every schematic.

## Mandatory model deliverables

`deliver` makes them. Give the user exactly these files unless they ask for more: the final views and xray boards are for you to inspect.

- **Model:** `ai-NAME.mpd`, with the [author, licence and title](docs/agent/cards/review.md#mpd-metadata-and-final-verification) that mark it as made by AI, and `ai-NAME.glb` for Blender. Keep the attribution of imported third-party sections.
- **Schematics:** images and one PDF, drawn from the finalized model.
- **Metrics:** `metrics.md`, the total time and the time of every stage, in seconds and as `hh:mm:ss`, with thinking time where known. Mark what you could not measure; never invent a number. `deliver` adds how many parts are not placed correctly.
- **Rebrickable parts list:** `ai-NAME-rebrickable.csv`.

Each model gets its own directory, which also keeps the working files.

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
| `search parts 'slope 45 2 x 2'` | find parts by name, size or what they do (`side studs`, `smooth top`, `clip`). Choose results marked `shelf` first, then `reserve`; [the parts shelf](docs/agent/reference/parts-shelf.md) pictures the shelf by job |
| `part CODE` | origin, body size, studs and sockets by face; several codes give one line each |
| `build PLAN` | build and check; `--quiet` prints one line, `--report FILE` saves everything |
| `lint PLAN` | suggested part savings and seams |
| `review PLAN --outdir DIR` | build, check, render previews and compare BOMs; `--draft` renders a failing model |
| `schematics FOLDER`, `schematics MODEL` | draw a design, or a built model |
| `deliver MODEL` | make the user's files and print the results card |
| `colours QUERY` | colour codes by name |

Never read library `.dat` files; `part`, `search parts` and `dimensions` answer part questions.

## Guides for specific subjects

Read these only when the brief needs them. Print one guide per command, because long output gets cut, or one section: `./ldraw-agent knowledge show PATH#SECTION`.

| Subject | Guide |
|---|---|
| Buildings, vehicles, spacecraft, animals | [Design models](docs/agent/guides/design-models.md), section `#architecture`, `#vehicles`, `#spacecraft` or `#animals-objects-and-interiors` |
| Angled walls, round towers, rings, balls, patterns | [Advanced techniques](docs/agent/guides/advanced-techniques.md) |
| Aircraft | [Aircraft](docs/agent/guides/aircraft.md) |
| Technic frames and mechanisms | [Technic guide](docs/agent/guides/technic.md) |
| Hoses, cables, chains and treads | [Flex authoring](docs/agent/guides/flex.md) |
| Large models in modules | [Compose modules](docs/agent/guides/compose-modules.md) |
| Parts by role or appearance | [Part information](docs/agent/guides/part-information.md) |
| Learning from real sets | [Find references](docs/agent/guides/find-references.md), [xray](docs/agent/guides/xray.md) |
| Every plan field and command | [Plans](docs/agent/reference/plans.md), [commands](docs/agent/reference/commands.md), [CLI contracts](docs/agent/reference/cli.md), [SNOT interfaces](docs/agent/reference/snot-interfaces.md) |

## Changing the toolkit or knowledge base

See [docs/maintainers](docs/maintainers/README.md). Changes are judged by the [benchmark](bench/README.md) of what agents build, not by passing tests alone. Setup and agent documentation goes in `docs/`.
