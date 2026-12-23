# Angled plate spans between clips without calculating angles

![Angled plate spans between clips without calculating angles](image.png)

- **Need:** a sloped plate at a chosen angle that fits the grid
- **How it works:** A sloped middle section of plates has a clip plate at each end, the clips facing opposite ways. The clips grip the handles of two handle plates, one raised on a stack of plates, so the hinges set the angle with no strain.
- **Numbers:** For a middle x studs long and y plates thick the slope is 2 atan(8(y - 1) / (20(x + 1))). The handle plates stand x + 4 studs apart, centre to centre, one y - 1 plates higher. x = 2 and y = 2, 3, 4, 5, 6 give 15.2, 29.9, 43.6, 56.1, 67.4 degrees; 3 x 4 gives 33.4, 4 x 4 gives 27.0. Drawn: x = 2 with y = 2 to 6, and flat.
- **Key parts:** 60478 1x2 plate with handle on end: the two hinge points; 63868 1x2 plate with horizontal clip: the ends of the sloped middle; 3023b 1x2 plates: the middle thickness and the lift under one handle; 6019 1x1 plate with horizontal clip, used in the flat version
- **Mount:** Fix both handle plates to the model at their two levels, 6 studs apart. Studs on the sloped top clip plate are free for surface detail.
- **Adapt:** Pick x and y for the slope you need; every whole-number pair fits the grid without strain. A longer middle gives gentler slopes, a thicker one steeper.
- **Care:** The drawn slopes are rounded to 15, 30, 45, 55 and 68 degrees. In the flat version the two 1x1 clip plates only touch and need a plate over them.

## Place it

```json
"assets": ["../../examples/techniques/0184-clip-handle-diagonals/model.mpd"]

{"id": "clip-handle-diagonals", "ref": "0184 - diagonal-45.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-311.293, 79.021, -30]}}
```

Its colours: 25 Orange, 7 Light_Grey, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0184 - diagonal-45.ldr` | result | 45 degrees: one handle raised 24 LDU, sloped middle four plates thick. | `"on": {"socket_at": [-311.293, 79.021, -30]}`; 2 undersides fit a host; other parts reach 9.4 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |
| `0184 - diagonal-flat.ldr` | variant | Flat bridge between two handle plates using two 1x1 clip plates. | see Mount: no free stud or underside that a host can reach |
| `0184 - diagonal-15.ldr` | variant | 15 degrees: rise 8 LDU, middle two plates thick. | `"on": {"socket_at": [-453.103, 162.299, 10]}`; 2 undersides fit a host; other parts reach 6 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |
| `0184 - diagonal-30.ldr` | variant | 30 degrees: rise 16 LDU, middle three plates thick. | `"on": {"socket_at": [-331.414, 130.385, -10]}`; 4 undersides fit a host; other parts reach 9.1 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |
| `0184 - diagonal-55.ldr` | variant | 55 degrees: rise 32 LDU, middle five plates thick. | `"on": {"socket_at": [-489.16, 161.819, -50]}`; 2 undersides fit a host; other parts reach 7.7 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |
| `0184 - diagonal-68.ldr` | variant | 68 degrees: rise 40 LDU, middle six plates thick. | `"on": {"socket_at": [-629.105, 107.415, -70]}`; 2 undersides fit a host; other parts reach 2.8 LDU past it, so join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0184](https://brick.camp/entry/clip-handle-switch-diagonals/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0184",
 "title": "Angled plate spans between clips without calculating angles",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a sloped plate at a chosen angle that fits the grid. A sloped middle section of plates has a clip plate at each end, the clips facing opposite ways. The clips grip the handles of two handle plates, one raised on a stack of plates, so the hinges set the angle with no strain.",
 "aliases": ["technique:0184"],
 "families": ["technique", "angles"],
 "subjects": ["sloped roof at any angle", "angled plate with clips and handles", "gentle ramp between two levels", "diagonal wall without math", "hinge slope table", "pitched roof panel", "angled hull section"],
 "techniques": ["stud tilt"],
 "key_parts": ["3023b", "6019", "60478", "63868"],
 "section": "0184 - diagonal-45.ldr",
 "model": "examples/techniques/0184-clip-handle-diagonals/model.mpd",
 "model_sha256": "19276e25d181c6dafbbde0b4296ba27e48dec5b968c2b709b653e6ceeab8df25",
 "parts_digest": "c152e3bce6e77be9",
 "preview": "examples/techniques/0184-clip-handle-diagonals/image.png",
 "source": "https://brick.camp/entry/clip-handle-switch-diagonals/"
}]
```
