---
name: ldraw-xray
description: 'Gives agents eyes on LDraw models (.ldr/.mpd): the ldraw-xray CLI and Python API render a model or one of its sections (submodels) with LeoCAD, adding highlight and ghost, x-ray through shells, a section shown in its parent, build steps, stud-direction maps, axes, poses and cutaways, and lay several views out on a labelled inspection board (mosaic.png) driven by replayable recipes. Covers installing LeoCAD, the LDraw parts library and the optional LDCad shadow library, settings such as LDRAW_DIR and doctor, the JSON output contract and exit codes, the sections then overview then specific-question workflow, the part selector language, connection checks, recipe layers, coordinates and cameras, and how to read the images. Use when you need to look at, inspect, render or check an LDraw model or submodel, see how a section is mounted, built or connected, or before running any ldraw-xray command.'
---

# ldraw-xray: look inside LDraw models

ldraw-xray renders an LDraw model (`.ldr` / `.mpd`), or one of its sections
(submodels), with LeoCAD. It adds what plain renders don't show: highlight
and ghost, x-ray through a shell, a section inside its parent, build steps,
stud-direction maps, axes, poses and cutaways. Several views can go on one
labelled board, `mosaic.png`. **Then open the PNGs and look.** Models and the
parts library are never modified.

## Before you start

```sh
ldraw-xray doctor          # "renders": true means you can render
```

- If `renders` is false, read `errors`. LeoCAD, the parts library
  (`LDRAW_DIR`) or both are missing. Ask the user to install or configure
  them, following README "Install". Don't download the library or install
  LeoCAD yourself unless asked.
- `sections`, `palette` and `mosaic` work without LeoCAD or a library.
- Inside the ldraw-xray repository, prefix commands with `uv run`. An
  installed tool runs as plain `ldraw-xray` or `python -m ldraw_xray`.
- Settings: flags override environment variables. Use `--library` or
  `LDRAW_DIR`, `--leocad` or `LEOCAD`, `--shadow` or `LDRAW_SHADOW` (the
  optional LDCad shadow library finds more joints), and `--cache-dir` or
  `LDRAW_XRAY_CACHE`.

## The contract

- Every command prints **one JSON object** on stdout, with absolute paths.
- Errors go to stderr as `{"error": "..."}`. Exit code 2 means bad input or
  setup, so fix the command. Exit code 1 means execution failed (LeoCAD or
  files). Error messages say what to change.
- Renders and boards return `images[]`, each with `image`, `shows`, `view`,
  `step`, `notes` and `warnings`. Boards with 2 to 12 images also return
  `mosaic`. Open those files, and read `notes` and `warnings`: empty
  selections and skipped parts are reported there.
- Output goes to `panels/*.png`, `mosaic.png`, `recipe.json` and
  `manifest.json`. A non-empty output directory is refused, so use a new one
  or pass `--force`.
- Each image takes a few seconds. Ask only for the views you need.

## Workflow

1. **List sections:** `ldraw-xray sections model.mpd`. Each section has
   `name`, `kind`, `placements`, `steps` and `parents`. Pass the exact name to
   `--section`, single-quoted, because names often contain spaces.
2. **Get oriented** with one overview board:
   `ldraw-xray board overview model.mpd --section 'wing.ldr' --output out/overview/`
3. **Ask the specific question** with the command that answers it. Here `M`
   is the model, `S` the section, `SEL` a selector and `OUT` the output
   folder.

| Question | Command |
| --- | --- |
| What does it look like from X? | `render M --section S --view front --view top -o OUT` |
| Where is it mounted? | `render M --section S --parent --highlight section --ghost -o OUT` |
| Which parts are these? | `render M --section S --highlight 'part:3647' --ghost -o OUT` |
| What's behind the shell? | `render M --section S --xray 'colour:15' [--highlight SEL] -o OUT` |
| Before and after x-ray, three sides | `board xray M --section S --select 'colour:15' --colour Xray_Glass -o OUT` |
| How is it built? | `render M --section S --steps [3,7-9] -o OUT` |
| Which way do studs point? | `render M --section S --stud-map -o OUT` or `board stud-map ...` |
| What's inside? | `board cutaway M --section S --view front --depths 0.35 0.5 0.65 -o OUT` |
| Where could it rotate? | `axes M --section S`, which returns a candidate `point` and `direction` |
| How does it move? | `board pivot M --section S --point X Y Z --direction X Y Z --moving SEL [--hardware SEL] [--angles 0 45 90] -o OUT` |
| Is it connected? | `connections M --section S`, which returns contacts, groups and overlap candidates |

4. **Anything else:** edit the `recipe.json` saved next to any result, or
   write a new one, and run `ldraw-xray board run recipe.json -o OUT`.
   Recipes support more than the flags do: recolouring, close-ups, contacts,
   collisions, components and custom cameras. Unknown fields are errors, and
   option values are JSON values, not strings. See
   [recipes and rendering](references/docs/docs-reference.md).

The views are `home` (LeoCAD's 3/4 view), `front`, `back`, `left`,
`right`, `top` and `bottom`.

## Selectors

The options `--highlight`, `--xray`, `--select`, `--moving` and `--hardware`
take a selector. Always single-quote it.

- `all`, or `section` for the submodel when it is rendered in its parent.
- `line:12,20-24`: lines of the source file.
- `step:3-5`: the source file's own step numbers. These include empty steps;
  `sections` reports them as `empty_leading_steps`.
- `part:3001*`: part numbers as a glob, with `.dat` optional.
- `colour:15,4`: LDraw colour codes.
- `ref:wing.ldr`: an exact part or submodel name.

`|` adds and `!` removes. Removals apply last, and a selector made only of
removals starts from `all`. For example, `'colour:15|!step:1'`.

## Rules that trip agents

- `--ghost` needs `--highlight`. `--xray` and `--stud-map` can't be combined.
- `--steps` needs the section on its own: no `--parent`, `--highlight` or
  `--ghost`.
- Bare `--parent` needs a unique parent. When there are several, the error
  lists them, so pass one by name.
- Boards with more than 12 images need `--no-mosaic`, for example with many
  steps or angles.
- In a parent render, `--highlight` selects the parent's placements. Use
  `section` to pick the whole submodel.

## Reading the images

- Magenta edges mark highlighted parts, or the parts new in that step. Pale
  grey marks ghosted context.
- A neon-green rod is the synthetic axis, not a part. Green dots are
  confirmed contacts and olive dots heuristic ones. Raspberry marks
  box-overlap candidates. Run `ldraw-xray palette` for the stud-map colours.
- LDraw −Y is up. `front` looks toward +Z, and `right` shows the model's
  right side, seen from −X. `--point` and `--direction` take section
  coordinates in LDraw units.
- Each view is framed on its own, so compare shapes across panels, not sizes.
  Pivot boards share one camera, so their poses are comparable.
- `connections` results and overlap candidates are evidence, not proof.
  Technic pin and axle mating isn't paired, and boxes overestimate rotated
  parts. Confirm visually before claiming a fit or a gap.

## Python

`from ldraw_xray import Session`. `Session()` reads `LDRAW_DIR`, `LEOCAD`
and `LDRAW_SHADOW`. `session.render(model, section=..., output=...,
layers=[...], views=[...])` returns the manifest, and
`session.board("out/recipe.json", output="replay")` replays a recipe. The
public `XrayConfig`, `Style`, `Camera` and `compose_mosaic` are documented in
the recipes reference.

Worked commands with example images for every feature are in the
[README](references/docs/README.md). The agent contract is in
[AGENTS.md](references/docs/AGENTS.md).

ldraw-xray `e8dbe8423690` (2026-11-06)

## Topics

- [recipes-and-rendering](references/docs/docs-reference.md) — Look up recipe structure, ordered layers, coordinates and cameras, style and image interpretation, and renderer limits.

## Source docs

- [AGENTS](references/docs/AGENTS.md)
- [README](references/docs/README.md)

Use the numbered contents in long documents to read one section.
