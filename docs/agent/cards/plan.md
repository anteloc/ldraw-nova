# Plan card

A plan is a JSON file of named placements; `build` turns it into an MPD. Every field is in the [plan reference](../reference/plans.md).

```json
{
  "version": 1,
  "author": "Your name",
  "sections": [{
    "name": "model.ldr",
    "description": "A red brick with a sideways tile",
    "steps": [
      [{"id": "base", "ref": "3001.dat", "colour": 4, "at": [0, 0, 0]}],
      [{"id": "top", "ref": "3022.dat", "colour": 1, "on": "base"}],
      [{"id": "lamp", "ref": "87087.dat", "colour": 15, "on": {"to": "top"}}],
      [{"id": "lens", "ref": "3070b.dat", "colour": 14, "on": {"to": "lamp", "face": "-Z"}}]
    ]
  }]
}
```

Each step is a list of placements, and a later placement may refer to an earlier one by `id`. The [recipes](../../../examples/recipes/README.md) are small plans that use every placement mode.

For a user model, name the contributing agents and versions as `author`, add `"license": "CC-BY-NC"` and start the root section's `description`, the model's title, with `[AI-GENERATED] `. The [delivery requirements](review.md#deliver) cover the rest.

## Place a part

A placement has an `id`, a `ref` (a part such as `3001.dat`, or a section such as `wing.ldr`), a `colour` and exactly one position:

| Position | Use it for |
|---|---|
| `"at": [x, y, z]` | explicit coordinates in the section, in LDU |
| `"on": "ID"` | an ordinary brick or plate stacked upright on another; `"offset_studs": [x, z]` shifts it by whole or half studs |
| `"on": {"to": "ID"}` | any part seated by a socket on a stud of another part, on top by default or on any face: see the [SNOT card](snot.md) |
| `"under": {"to": "ID"}` | any part hung by one of its studs in a socket of the part above, such as an inverted slope or a chassis plate |
| `"on": {"to": "ID", "hole": "hole-1", "pin": "grip-0"}` | Technic pins, axles and the parts on them, by port: see the [Technic card](technic.md) |
| `"join": {"to": "ID", "holes": {"hole-0": "hole-0"}, "side": "+X"}` | a Technic beam or module laid on another by matching holes; the pins are inserted for you |
| `"attach": {...}` | aligning named module anchors (plan reference) |

Turn a part with `"orient": {"up": "-Z"}`: its studs then point toward -Z. Add `"x": "+Z"` to say where its local +X points. Directions are `+X -X +Y -Y +Z -Z up down`. `"yaw": 90` turns a part about the vertical axis.

`"repeat": {"count": 4, "step": [40, 0, 0]}` copies an `at` placement in a row (IDs `id-0` to `id-3`). `"count": [4, 2]` with `"step": [[40, 0, 0], [0, 0, 20]]` makes a grid (IDs `id-0-0` to `id-3-1`).

## Fill the gaps that remain

Use `fill` last, only for gaps that no technique or finished piece covers. It lays plain bricks, plates or tiles there, with staggered seams:

```json
{"id": "gap", "colour": 320, "at": [0, 0, 0], "fill": {"with": "bricks", "size": [12, 9, 2],
  "holes": [{"at": [3, 1, 0], "size": [6, 7, 2]}]}}
```

`size` is studs wide, layers high, studs deep from the lower left front corner `at`; holes, for everything built otherwise, count from there too. [All fields](../reference/plans.md#fill-a-gap).

## Organise larger models

- Put each module (wing, floor, cab, panel) in its own section with its own origin, and build it upright. Place it like a part: `{"id": "wing-left", "ref": "wing.ldr", "colour": 15, "at": [...]}`. Parts inside the module that use colour 16 take the placement's colour.
- Place the other side of a symmetric model with `"mirror": "x"` (or `y`, `z`) on the module's placement: each part becomes its own mirror image with a proper rotation, or its Left/Right partner. A part with a real handedness, such as a worm, must be placed by hand.
- A path such as `wing-left/flap` names a part inside a placed module; `on.to` accepts paths.
- Write a `generate.py` that emits the plan when the model has loops, mirrored halves or many similar parts. Keep repairs in the generator so a rebuild preserves them.
- Keep the first section, the model root, short: it places modules.
