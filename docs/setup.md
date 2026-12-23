# Local setup

Run `./setup.sh` from this checkout, on any supported system; it includes flex synthesis by default.
It runs the part for your system (`scripts/setup-macos.sh`, `scripts/setup-linux.sh`, or
`scripts/setup-win-wsl.sh` for Windows inside WSL2), which checks your machine, shows what it will
install and asks before changing anything, then runs the same installer (`scripts/setup-core.sh`). It installs the pinned tools and library below into
this checkout, in a project-local uv tool layout. No shell profile or global tool
install is changed.

**You install LeoCAD yourself, first.** Setup never installs it: it is a system-wide app that you
also use to open the generated `.mpd` models. Get it from [leocad.org](https://www.leocad.org/).

| System | Install LeoCAD |
| --- | --- |
| macOS (Apple silicon or Intel) | open the `.dmg`, drag `LeoCAD.app` to `/Applications` |
| Linux (x86_64 or arm64) | AppImage or package, so that `leocad` is on `PATH` |
| Windows | WSL2 with Ubuntu (`wsl --install -d Ubuntu-24.04`); clone into your Linux home, not `/mnt/c`; install the **Linux** LeoCAD inside WSL2, system-wide, with `leocad` on `PATH`; WSLg (current WSL) shows its window |

On Windows you can additionally install LeoCAD for Windows to open the generated models (they appear
under `\\wsl$\<distribution>\...`). Nova's renders do not use it: they run the Linux LeoCAD inside
WSL2 and pass it Linux paths.

**Rendering on Linux and WSL2 needs an X display**, even though nothing appears on screen: the
Linux LeoCAD opens an OpenGL context through Qt's X11 plugin for its command-line renders. A desktop
session provides one; in WSL2, WSLg provides one (`DISPLAY=:0`), so no Xvfb is needed while WSLg is
on; on a headless machine, or WSL2 without WSLg, start Xvfb first
(`Xvfb :99 -screen 0 1920x1080x24 & export DISPLAY=:99`), as ldraw-nova-docker does. LeoCAD's AppImage
also uses the system's OpenGL (Mesa) and X libraries; on Ubuntu these are `libgl1 libglx-mesa0
libegl1 libgl1-mesa-dri libxkbcommon-x11-0 libxcb-cursor0 libxcb-icccm4 libxcb-image0 libxcb-keysyms1
libxcb-randr0 libxcb-render-util0 libxcb-shape0 libxcb-xinerama0 libnss3 libdbus-1-3 fontconfig`.
If renders come out black or fail in WSL2, `export LIBGL_ALWAYS_SOFTWARE=1` switches to software OpenGL.

```sh
./setup.sh --check   # checks and the list of what would be installed; changes nothing
./setup.sh           # asks, then installs
./setup.sh --yes     # answers yes to every question (unattended)
```

Questions the scripts can ask: whether to install the listed tools into this checkout (default no);
whether to continue when LeoCAD is not found, which only disables rendering (default no); and, on
Debian/Ubuntu only, whether to install missing `curl`/`tar`/`unzip` with `sudo apt-get` (default no;
with `--yes` only when `sudo` needs no password). LeoCAD is found through `LEOCAD`, then `leocad` on
`PATH`, then `/Applications/LeoCAD.app` on macOS.

When LeoCAD is found, setup ends with a **test render**: one brick through `./ldraw-agent cad-check`,
the renderer that `review` uses, with the checkout's own parts library. If it fails, setup prints the
error and what to check for your system, and exits with status 1; the tools stay installed. Fix LeoCAD,
then run `./setup.sh --check`, which repeats the test render without reinstalling anything.

| Component | Version | Location |
| --- | --- | --- |
| uv | 0.9.3 | `bin/uv`, `bin/uvx` |
| ldraw-xray | 0.5.0 | `bin/ldraw-xray` |
| jev-rerank | 0.5.0 | `bin/jev-rerank` |
| ldraw-annotator-nova | 0.5.0 | `bin/ldraw-annotator` |
| lsynth-nova | 0.5.0 | `bin/lsynth` and the Python integration in `.venv/` |
| ldraw-mujoco | 0.5.0 | `bin/ldraw-mujoco` |
| x2cad, with its `preview` and `bricks` extras | commit `f7e6477` | `bin/x2cad` |
| bun | 1.4.4 | `bin/bun` |
| mpd2glb | 0.9.1 | `bin/mpd2glb.mjs`, run through `scripts/mpd2glb.sh` |
| Model selector viewer | ldraworg-library `a38efc7` | `bin/ldbi-viewer/` |
| Official LDraw library | current `complete.zip` | `data/ldraw/` |
| Nova and test dependencies | `uv.lock` | `.venv/` |

Tool environments live in `bin/uv-tools/`, downloaded Python in `bin/python/`,
and uv's cache in `.cache/uv/`. All are ignored by Git. Only `bin/.gitkeep` is
tracked in `bin/`. The supplied `data/ldraw-info.db` and annotated sources remain
project data; setup does not replace them or download another database.

Setup supports macOS and Linux on arm64/x86_64, and Windows through WSL2.
It needs `curl`, `tar`, `unzip` and network access to the pinned GitHub releases
and the official LDraw library. uv provisions Python 3.13 when needed. Poppler (`pdftotext`) is optional:
the specification text is committed in `docs/ldraw-specs.pages.json` and `pdftotext` is only a fallback if the PDF changes.
On headless Linux, provide a display for LeoCAD such as Xvfb; on WSL, use WSLg.

Setup reinstalls the six tools from uv's cache, reuses matching uv, bun, mpd2glb and an
existing complete library, syncs Nova with `--locked`, then runs Nova doctor,
index, a PDF extraction check, xray doctor, and the model selector index. A failed prerequisite stops
setup; fix it and rerun. Inspect xray's `renders` and `errors` fields before
rendering. To refresh the library, move `data/ldraw` aside and rerun. Extraction
is staged under `.cache` before publication; incomplete existing libraries are
reported rather than overwritten. The upstream `complete.zip` is not pinned,
so a fresh download may contain newer parts.

## MuJoCo checker

Setup installs `bin/ldraw-mujoco` from the pinned GitHub release wheel in an isolated uv tool environment, like the other tools. `./ldraw-agent doctor` reports the executable, version and shadow sources.

## Environment and tool discovery

Setup prints exports using the checkout's absolute path. Set them in the shell
that launches your agents; restart the terminal/editor as needed. From the root:

```sh
export LDRAW_DIR="$PWD/data/ldraw"
export LDRAWDIR="$LDRAW_DIR"
export LDRAW_XRAY_CACHE="$PWD/.cache/ldraw-xray"
export LDRAW_ANNOTATOR_DB="$PWD/data/ldraw-info.db"
# LeoCAD is taken from your system install (/Applications/LeoCAD.app or `leocad` on PATH).
# Set LEOCAD only if yours is somewhere else:
# export LEOCAD=/absolute/path/to/LeoCAD
# Optional semantic search credentials (never commit or print their values):
# export TYPESAFE_API_KEY=...
```

Do not add all of `bin/` to PATH: its uv should not shadow your own. Invoke tools
as `bin/ldraw-xray`, `bin/jev-rerank`, `bin/ldraw-annotator`, `bin/lsynth` and `bin/x2cad`. Nova resolves
external tools from its own `bin/` first, then PATH. LeoCAD is your system install, never
a copy in `bin/`: `LEOCAD` first, then `leocad` on PATH, then
`/Applications/LeoCAD.app/Contents/MacOS/LeoCAD`, the same order ldraw-xray uses.

Nova's library precedence is `--library`, `LDRAW_DIR`, `LDRAWDIR`, then the
checkout's `data/ldraw` when present. Empty variables are unset. External CLIs
need the exports above or their own explicit flags; Nova's defaults do not set
the parent shell's environment. `LDRAW_SHADOW` can select optional connector
shadows; Nova automatically uses its supplied `data/offLibShadow`, while xray
needs `--shadow data/offLibShadow` to inspect with those same shadows.

Jev requires `TYPESAFE_API_KEY` if you want semantic search; set it yourself in your shell.
Local knowledge search and explicit `discover search --engine fts` work without it.
The annotator needs no provider credentials when the agent working in this repository does
the annotation, as in [annotate with your own agent](https://github.com/anteloc/ldraw-annotator-nova#annotate-with-your-own-agent);
see also the [annotation guide](agent/guides/annotate-models.md).
Neither installation nor verification makes paid model calls.

Change tool versions in `scripts/setup-tools.sh`. The selector viewer pin is
in `scripts/setup-viewer.sh`; a changed pin or missing core assets triggers a
fresh download, staged before replacing the installed viewer. For xray and LSynth also update
`pyproject.toml` and regenerate `uv.lock`, keeping the CLI and Nova environment
on the same version. x2cad has no releases yet, so its pin is a commit; when you change
it, update the `x2cad-*` skills in `.agents/skills/` and `skills-lock.json` to the same commit. To remove installed files, remove `bin/` contents except
`.gitkeep`, `.venv`, `data/ldraw`, `.cache/uv` and `.cache/ldraw-xray`. Preserve
other project data and any evidence you need.

## Verify changes to setup

The full test suite exercises flexible models; standard setup includes the engine. Select this checkout's library explicitly if your shell has
exports from another project:

```sh
./setup.sh
LDRAW_DIR="$PWD/data/ldraw" .venv/bin/python -m pytest -q
```

Focused setup tests use temporary tool stubs and archives, with no network or
provider calls:

```sh
.venv/bin/python -m pytest tests/test_setup.py tests/test_resources.py tests/test_discovery.py -q
```

LSynth needs no API key or additional environment variable. Its standalone CLI
bundles its configuration and synthesis parts; see `bin/lsynth --help` and
`bin/lsynth --list`. For custom standalone definitions, use `-c FILE` or
`LSYNTH_CONFIG`. `--install-parts` explicitly copies support parts into a library;
setup does not modify the official library this way. Nova
uses the same pinned wheel in `.venv` for Python imports and synthesis. For
direct environment syncing, retain it with
`bin/uv sync --locked --extra test`. LSynth is a required Python dependency
and is retained by ordinary environment syncing.


## Model selector

Setup includes a model selector for Nova's construction references. Launch it from the project root:

```sh
./model-selector.sh
# Alternate port, without opening a browser:
./model-selector.sh --port 9000 --no-open
```

The default address is `http://127.0.0.1:8770/`. Search annotated models, sort by
part count, inspect them in 3D, download MPDs, and copy a prompt with the local
model path. See [the selector guide](../model-selector/README.md).

The Python server and pages are tracked in `model-selector/`; downloaded
ldbi/three.js assets and their licence live in ignored `bin/ldbi-viewer/`.
The generated catalog lives in ignored `output/model-selector/` and is rebuilt
by setup and each server start. No Bun, Node, GLB converter, account, or API key
is needed. Library precedence matches Nova (`--library`, `LDRAW_DIR`, `LDRAWDIR`,
then `data/ldraw`); annotated models always come from this repository.

## Optional description snapshot for regex search

Run `./ldraw-agent export-parts-descriptions` to create the Git-ignored
`data/parts-descriptions-full.tsv` if absent. It is a complete UTF-8 snapshot of
`PARTS_DESCRIPTIONS`, not another authoritative source. Existing exports remain
untouched unless `--force` is supplied; refresh after updating the DB.
[Part-information methods](agent/guides/part-information.md) cover regex, SQL,
FTS, Jev, categories and dimensions. Informational part commands require no
installed LDraw library; explicit geometry inspection and model building do.
