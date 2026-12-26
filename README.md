# ldraw-nova

**Give an AI agent a model idea. Guide it, let it build it, and get an LDraw LEGO© model.**

Some of the things you get when the building process finishes:

- **Metrics:** timings for each stage, including planning, tool execution and thinking where exposed by the runtime.
- **Schematics:** drawings of the finished model (views, cuts, floor plans, submodels), as images and as a PDF you can zoom into.
- **Blender model and parts list:** `ai-NAME.glb`, and `ai-NAME-rebrickable.csv` to import into [Rebrickable](https://rebrickable.com/).
- **[LDraw](https://www.ldraw.org/) model:** a single `ai-NAME.mpd` file with...
	- **📐** [**Model's physics**](#physics-validation) validated by the agent via [MuJoCo](https://github.com/google-deepmind/mujoco)
	- Agent-related **metainfo** and **licensing** like e.g.
	
	  ```text
		0 FILE model.ldr
		0 [AI-GENERATED] Harbour tower crane
		0 Name: model.ldr
		0 Author: Claude Code (Claude Sonnet 5.5, claude-sonnet-5-5)
		0 !LDRAW_ORG Model
		0 !LICENSE CC-BY-NC
		0 Allows sharing and adapting for noncommercial purposes only, with attribution to the AI that authored the current model.
		0 !KEYWORDS AI, AI-generated
	  ```

Also, a **converter script**  `prepare-glb.sh` is provided to convert `.mpd`  produced models into  `.glb` format, to be edited in **Blender** and other 3D and CAD editors.

Take a look at [the video](https://youtu.be/YDjjxGqWpgU) for [ldraw-nova **v0.6.0**](https://github.com/anteloc/ldraw-nova/tree/v0.6.0) running inside [ldraw-nova-docker](https://github.com/anteloc/ldraw-nova-docker/tree/v0.6.0):

[<img src="img/ldraw-nova-yt-thumb.jpg">](https://youtu.be/YDjjxGqWpgU)

## Install - Dockerized v0.6.0

> [!IMPORTANT]
> This is the **recommended** installation method to get **ldraw-nova** running "the easy way" 😉
> However, this **v0.6.0** is now **outdated** and lacking some features mentioned on this README.
> 
> Also, some tooling used by agents take advantage of [jev-rerank](https://github.com/anteloc/jev-rerank), a **semantic search tool** with **re-ranking** backed by  [TypeSafe's Jev System One](https://typesafe.ai/) .
>  
>  In order to make it work:
> - **Set** `TYPESAFE_API_KEY` value on the web UI's **Settings** section.
> - **If you don't have a TypeSafe API key**, agents will use a **FTS (Full Text Search)** strategy as a fallback.

Run **ldraw-nova** as a web app, with Docker. You'll need [Git](https://git-scm.com/downloads) and [Docker](https://docs.docker.com/get-started/get-docker/).

To build the Docker image, two sibling repos are required:

- [`ldraw-nova`](https://github.com/anteloc/ldraw-nova): this one, of course 😉
- [`ldraw-nova-docker`](https://github.com/anteloc/ldraw-nova-docker): provides both Docker configuration and the web app.

**1. Clone** both repos side by side, at the **same tag**, so they work together:

```bash
git clone --branch v0.6.0 https://github.com/anteloc/ldraw-nova.git
git clone --branch v0.6.0 https://github.com/anteloc/ldraw-nova-docker.git
```

**2. Build** the Docker image. The first build takes a while and needs about 5 GB of disk space:

```bash
cd ldraw-nova-docker
docker compose build
```

**3. Start** the app:

```bash
docker compose up -d
```

**4. Open** it in your browser:

- **https://localhost:8443**: needed for VR on Meta Quest 3. The certificate is self-signed, so accept the browser's warning the first time.
- **http://localhost:8765**: plain HTTP, no certificate warnings. Use it if the self-signed certificate gets in the way. VR won't work over it.

Other devices on your network can reach the app by your computer's IP instead of `localhost`, e.g. `https://192.168.1.20:8443` from a Quest 3. The app has no login, so only run it on networks you trust.

To stop it: 

```bash
docker compose down
```

## Install - main branch

> [!NOTE]
> This installs the **current** ldraw-nova on your own machine, without Docker.
> Everything goes inside the cloned folder (about 1.5 GB): nothing is installed system-wide and your shell profile is not edited.
> The only exception is optional: on Debian/Ubuntu, setup offers `sudo apt-get` if `curl`, `tar` or `unzip` are missing.

Run **ldraw-nova** on **macOS** (Apple silicon or Intel), **Linux** (x86_64 or arm64) or **Windows** through WSL2 with Ubuntu. You'll need [Git](https://git-scm.com/downloads), `curl`, `tar`, `unzip`, network access, and an AI agent that reads `AGENTS.md`, such as [Claude Code](https://claude.com/claude-code) or [Codex](https://github.com/openai/codex).

**1. Install** [LeoCAD](https://www.leocad.org/) yourself, as setup never installs it. Agents use it to render the images they inspect, and you can use it to open the models they generate:

| System  | Install LeoCAD |
| ------- | -------------- |
| macOS   | Open the `.dmg`, drag `LeoCAD.app` to `/Applications`, then open it once so that macOS lets it run. |
| Linux   | Install the AppImage or the package, so that `leocad` is on your `PATH`. |
| Windows | In PowerShell, run `wsl --install -d Ubuntu-24.04` once. In the Ubuntu terminal, install the **Linux** LeoCAD so that `leocad` is on your `PATH`; WSLg shows its window. |

On Linux and WSL2, LeoCAD needs an X display to render, even when nothing appears on screen: a desktop session or WSLg provides one, and a headless machine needs Xvfb. See [Local setup](docs/setup.md) for the OpenGL and X libraries it uses.

**2. Clone** the repo. On Windows, do it in the Ubuntu terminal, inside your Linux home (not under `/mnt/c`):

```bash
git clone https://github.com/anteloc/ldraw-nova.git
cd ldraw-nova
```

**3. Check** your machine. This changes nothing: it finds LeoCAD and lists what would be installed:

```bash
./setup.sh --check
```

**4. Install** the tools and the LDraw parts library. Setup asks before changing anything (`--yes` answers yes to every question) and ends with a one-brick test render:

```bash
./setup.sh
```

**5. Set** the environment. Setup prints a few `export` lines (`LDRAW_DIR`, `LDRAWDIR`, ...): add them to `~/.zshrc` on macOS, or to `~/.bashrc` and `~/.profile` on Linux and WSL2. Optionally, add your TypeSafe API key for semantic search; without it, agents fall back to full-text search:

```bash
export TYPESAFE_API_KEY=...
```

Then open a new terminal, so that it picks up the new variables.

**6. Verify** that every tool is found:

```bash
./ldraw-agent doctor
```

**7. Build** a model: start your agent from the repo root, in that new terminal, and give it a model idea, e.g. *"Build a harbour tower crane"*. Results (LDraw and Blender models, schematics, timings and the parts list) go to `output/<task>/`, and the agent ends with a card that links them all.

For details, options and troubleshooting, see [Local setup](docs/setup.md). To browse the reference models agents learn from, run `./model-selector.sh` and open http://127.0.0.1:8770/.

## Why all of this?

Well, to summarize: I did this in order to get **agentic LLMs capable of designing buildable, physical things!**

Finding **LDraw**, an **assembly language** (pun intended! 😜) that would be at the same time **simple**, **low level**, and **executable** in order to **produce 3D CAD models**, gave me the idea of **experimenting** with both **ChatGPT** and **Claude** in order to try and make them **code in LDraw**, same as they do with other programming languages.

To my surprise, even though this language is heavily focused on **math** (parts rotations, positioning...), which LLMs are **usually bad** at, **agents did pretty well** instead on initial tests, and subsequent projects also yielded **good results**, but **never enough** in order to consider generated models to be correct:

- **Initial research:** [ldbuilder-ai](https://github.com/anteloc/ldbuilder-ai)
- **1st attempt** at an agentic python tooling: [py2bricks](https://github.com/anteloc/py2bricks)
- **2nd attempt**: [py4bricks](https://github.com/anteloc/py4bricks)

These three attempts, and quite some other experimentation, led me to the following **conclusions**:

**💡 Conclusion 1:** there is a **minimum resistance path to geometry math** for agents, i.e.:

- **Giving the agents tooling** to generate LDraw sources would **sidestep (evil!) geometry math**
- ... because they do way **better** at generating **python code** that **produces math**
- ... **than on producing math themselves!**

**💡 Conclusion 2:** 

- Agents tend to do **better when learning** from python **code** that **produces models**
- ... than from **models themselves** (LDraw's evil geometry, again...)

Then, the **only thing left 🤔** was to create a python-based tooling with the required **primitives, verbs, constructive vocabulary**... so agents would **learn by example** and **do similar things on their own.**

Which proved to be really **hard to get right**, even if vibe coding it... until **GPT-6 Astra** and **Claude Opus 5.5** arrived... and **vibe-coded it right!** 🚀🚀🚀

## How it works

**ldraw-nova** provides the tools, examples and instructions an agent needs to design models with real LDraw parts. 

The process is as follows:

1. The agent takes a **prompt**.
2. **Reads** [instructions.md](./instructions.md) and related documents to [LDraw language](https://www.ldraw.org/) and LEGO© models building.
3. **Retrieves construction guidance and examples**, adapts their principles, and plans the structure, submodels and appearance. Part-information searches resolve specific details as needed.
4. **Iteratively**:
	1. Renders images from the model/submodel(s)
	2. Inspects them, adjusts positioning, aesthetics... and back to rendering
5. ... until it considers the **model finished** and ready to deliver!

Provided tooling helps the agent in:

- **Finding** suitable parts.
- Also, **example models** and **submodels** to start with.
- **Collision** and **gaps detection** for placing parts correctly.
- **Physics validation** for detecting stability issues.
- **Headless rendering** for inspecting current results.
- and more...

The agent starts from construction guidance and examples, then authors an editable
JSON plan using the existing tooling. For example, [Copper Lane](examples/copper-lane/README.md)
includes its [plan](examples/copper-lane/scene.plan.json), optional
[Python generator](examples/copper-lane/generate.py), and resulting
[MPD](examples/copper-lane/copper-lane.mpd). Python can help author plans when
needed; a new generator is not required for each model.

```mermaid
flowchart TD
    brief[Brief] --> knowledge[Construction guidance and examples]
    knowledge --> plan[Adapt principles into a JSON plan]
    plan --> build[Existing build tooling]
    build --> model[LDraw model]
    model --> review[Inspect and repair]
    review --> plan
```

## Physics validation

Generated models **physics** are now **validated for stability** via [MuJoCo](https://github.com/google-deepmind/mujoco), wrapped on a **new agentic tool** named [ldraw-mujoco](https://github.com/anteloc/ldraw-mujoco#check-a-model-stage-by-stage) to build a **physics debugging tool** 🤓

Validation process is **iterative**, with this new tool reporting **geometry** and **stability errors** to the agent like a debugger would do.

Error reports include **references** to the LDraw **source code lines** causing the errors and **fix hints**, so the agent can fix exactly those lines and validate again:

```mermaid
flowchart LR
    M(["model.mpd"]) --> I
    I["<b>1 · interference</b><br/>Do parts clip into each other?<br/><br/><i>pyldraw3: reads the model<br/>libigl: measures overlaps</i>"]
    S["<b>2 · support</b><br/>Is every part held by its connectors?<br/><br/><i>pyldraw3: finds connections<br/>MuJoCo: builds the bodies<br/>libigl: checks what touches</i>"]
    H["<b>3 · hold</b><br/>Does it stay put for 5 s?<br/><br/><i>MuJoCo: simulates gravity</i>"]
    P(["passed"])
    F["<b>agent applies the fixes</b><br/>edits the lines the report names"]

    I --> S
    S -->|both pass| H
    H -->|holds| P
    S -->|clash, misaligned<br/>or floating| F
    H -->|a part moved| F
    F --> I

    classDef ok fill:#e6f4e6,stroke:#3b8f3b,color:#143314
    classDef fix fill:#fff1dc,stroke:#c77a00,color:#4a2c00
    class P ok
    class F fix
```

## Agent's informational sources

These are some of the guides and references given to the agent in order to make it a builder:

| I want to…                            | Read…                                                                                                              |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Ask an agent to generate a model      | [Agent instructions](instructions.md)                                                                              |
| Improve shape, colour and detail      | [Visual design guide](docs/agent/guides/design-models.md)                                                                 |
| Build vehicles                        | [Vehicle workflow](docs/agent/guides/design-models.md#vehicles) and [examples](examples/vehicle-atlas/README.md)                        |
| Build advanced spaceships             | [Spaceship workflow](docs/agent/guides/design-models.md#spacecraft) and [atlas](examples/spaceship-atlas/README.md)                     |
| Learn a submodel and grow an atlas    | [Build-manual workflow](docs/agent/guides/review-models.md)                                                               |
| Build Technic structures              | [Structural workflow](docs/agent/guides/technic.md) and [examples](examples/technic-atlas/README.md)                      |
| Build with mechanisms                 | [Mechanism workflow](docs/agent/guides/mechanisms.md) and [build manuals](examples/mechanism-atlas/README.md)             |
| Answer a specific part question | [Part information: SQL, regex, FTS, Jev, categories and dimensions](docs/agent/guides/part-information.md) |
| Find reusable constructions | [Reference discovery](docs/agent/guides/find-references.md) and [reference atlas](examples/reference-atlas/README.md) |
| Organize a large model                | [Module workflow](docs/agent/guides/compose-modules.md) and [Copper Lane example](examples/copper-lane/README.md)       |
| Understand connections and checks     | [Geometry](docs/agent/guides/place-parts.md), [snapping](docs/agent/reference/connections.md) and [validation](docs/agent/reference/validation.md)  |
| Look up a command or file-format rule | [Tool reference](docs/agent/reference/cli.md) and [LDraw rules](docs/agent/reference/ldraw.md)                           |

## Development

Currently, there are several open issues:

- **Update** the now outdated **ldraw-nova-docker** to work with the current ldraw-nova
- **Multi-agentic workflows:**  involve low-end agents like Luna, Haiku, etc. in the generative process.
- **Improve efficiency:** generative process is currently slow.
- **Add and improve** more **model families**
- **Building models from manuals:** still WIP, agents visually recognizing the parts shown in manuals is currently inaccurate.

## Contributing

COMING SOON

## Acknowledgements

I'd like to thank the following:

- [The LDraw Community](https://www.ldraw.org/)
- [LDView](https://tcobbs.github.io/ldview/)'s Travis Cobbs (@tcobbs), and contributors.
- [LeoCAD](https://github.com/leozide/leocad)'s Leonardo Zide (@leozide), and contributors.
- [LDCad](https://www.melkert.net/LDCad) and Shadow Library, Roland Melkert.
- [ldraw.rs](https://github.com/segfault87/ldraw.rs)'s Park Joon-Kyu (@segfault87), and contributors.
- [pyldraw3](https://github.com/hbmartin/pyldraw3)'s  Harold Martin (@hbmartin), and contributors.

... and thanks to all of the many other LDraw creators!

**NOTE:** For this work, I've used many LDraw models, libraries, tools, docs... from many sources.

There is a lot **amazing people** that generously contributed to this, even for **decades**, by **generously donating their finest work** to the public domain and open source community. 

If you think you should be included on this section, please **drop me an email!**

## Trademarks

**LEGO(R)** is a trademark of the **LEGO Group** of companies which does not sponsor, authorize or endorse this software.
