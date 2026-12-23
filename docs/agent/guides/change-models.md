# Change an existing model

Use this when the brief names a model to improve, or to vary into a new one. Study it through its schematics, try the change on a drawing, then build it. The JSON plan stays the only place where the design is written: schematics are drawn from the built model.

```mermaid
flowchart LR
    A[Study the sheets] --> B[Try the change<br>on a drawing] --> C[Write it<br>in the plan] --> D[Build and review] --> E[Redraw<br>and compare]
    E -->|not as intended| B
```

Work in a new `output/TASK/` folder. Leave the original model's folder as it is: write your schematics, plan and renders to your own.

## 1. Study the original

Open the images in its `schematics/` folder. If it has none, or they are older than the MPD, draw them into yours:

```sh
./ldraw-agent schematics PATH/ai-ORIGINAL.mpd --outdir output/TASK/original
./ldraw-agent schematics PATH/ai-ORIGINAL.mpd --outdir output/TASK/original --section tower.ldr
```

| Sheet | Shows |
|---|---|
| `overview` | front, left side and top to one scale, and a view at an angle |
| `cuts`, `plans` | two upright cuts and three floor plans: how it is built inside |
| `submodels` | the largest submodels, with their number of copies, parts and size |
| `NAME` (with `--section NAME.ldr`) | one submodel, drawn like the overview |

Each sheet is a short Python script beside its image. Edit your copy to see something else, for example `CUT_X` and `CUT_Z` in `cuts.py` or `PLANS_Y` in `plans.py`, and rerun the command: it never overwrites a script. Load the `x2cad-bricks` skill before writing new drawing code.

List what must stay and what must change before going on, with the submodels each change touches.

## 2. Try the change on a drawing

Copy a sheet script to a new name, such as `original/shorter.py`, and change `build` right after `b.model(...)`. This takes out the storeys between y = -456 and y = -744 and lowers what stood on them:

```python
from dataclasses import replace

lower = [part for part in build if part.at[1] >= -456]
upper = [replace(part, at=(part.at[0], part.at[1] + 288, part.at[2])) for part in build if part.at[1] < -744]
build = lower + upper
```

To add instead of remove:

```python
build += b.model(MODEL, at=(0, -144, 0), name="floor.ldr")       # one more floor, six bricks up
build.append(b.part("3001", at=(40, -24, 0), color=4, turn=90))  # one new brick
```

Draw only that sheet while you try things, and open its PNG:

```sh
LDRAWDIR="$PWD/data/ldraw" bin/x2cad draw output/TASK/original/shorter.py -o output/TASK/original/shorter.hgl
```

A drawing settles proportions, rhythm and where things meet. It does not check studs or clashes; `build` does.

Positions are the same LDU in a drawing and in a plan. **Turns are opposite: `turn=90` in x2cad is `yaw: -90` in the plan.**

## 3. Write it in the plan

| You have | Do |
|---|---|
| The original's `generate.py` | copy it and the files it imports into your folder, and change them there |
| Only its `model.plan.json` | copy that; correct its relative paths |
| Only the MPD | list it under `assets` in a new plan and place its submodels by name |

```json
{"assets": ["../ORIGINAL/ai-ORIGINAL.mpd"],
 "sections": {"model.ldr": {"parts": [{"ref": "tower.ldr", "colour": 16, "at": [0, 0, 0]}]}}}
```

Rebuild the untouched copy first: it must give the original's part count, so that later differences are yours.

Keep crediting the original's authors: submodels taken from `assets` keep their own author and licence lines, and in a copied plan or generator you add yourself to `author` instead of replacing it.

## 4. Build, redraw and compare

Build and review as usual, then draw the new model:

```sh
./ldraw-agent schematics output/TASK/ai-NAME.mpd
```

For a sheet you edited, first copy its script to `output/TASK/schematics/` and point `MODEL` at the new file, so both drawings show the same view. Open each pair of images side by side.

Check that everything on the first list stayed and everything on the second changed. Fix the plan, never the drawing.
