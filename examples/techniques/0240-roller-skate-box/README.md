# Tiny closed box around stacked roller skates

![Tiny closed box around stacked roller skates](image.png)

- **Need:** A very small near-cube with smooth tiled faces on all six sides
- **How it works:** Three minifigure roller skates stack into a core, the middle one turned 90 degrees and the lowest upside down, so their wheels point to all four sides. Upright 1 x 2 tiles cover the four sides on the wheels and 1 x 1 tiles close top and bottom.
- **Numbers:** 36 by 36 LDU wide and 40 LDU high; four 20 x 40 side tiles; corners open as 8 by 8 LDU slots; 9 parts.
- **Key parts:** 11253 Roller skates that make the core with studs facing outward; 3069b Upright side tiles; 3070b Top and bottom tiles
- **Mount:** All six faces are smooth tiles, so it has no free stud or socket; take off a 1 x 1 tile to reach a skate stud or socket.
- **Adapt:** Change tile colours per face for a crate or die. The size is fixed by the skate stack.
- **Care:** Side tiles rest against the wheels and may grip loosely.

## Place it

```json
"assets": ["../../examples/techniques/0240-roller-skate-box/model.mpd"]

{"id": "roller-skate-box", "ref": "0240 - closed-skate-box.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 10 Bright_Green, 14 Yellow, 71 Light_Bluish_Grey, 72 Dark_Bluish_Grey, 0 Black. Add `"recolour": {"10": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0240 - closed-skate-box.ldr` | result | Closed box: three skates inside six tiled faces. | see Mount: no free stud or underside that a host can reach |
| `0240 - opened-skate-box.ldr` | other view | Box with two sides and lid left off to show the skate core. | – |

Source: [brick.camp 0240](https://brick.camp/entry/roller-skate-box/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0240",
 "title": "Tiny closed box around stacked roller skates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A very small near-cube with smooth tiled faces on all six sides. Three minifigure roller skates stack into a core, the middle one turned 90 degrees and the lowest upside down, so their wheels point to all four sides. Upright 1 x 2 tiles cover the four sides on the wheels and 1 x 1 tiles close top and bottom.",
 "aliases": ["technique:0240"],
 "families": ["technique", "solids"],
 "subjects": ["tiny cube", "small smooth box", "micro crate or package", "dice or block", "cube with no studs showing", "sideways studs in tiny space", "roller skate trick"],
 "techniques": ["polyhedron 6"],
 "key_parts": ["11253", "3069b", "3070b"],
 "section": "0240 - closed-skate-box.ldr",
 "model": "examples/techniques/0240-roller-skate-box/model.mpd",
 "model_sha256": "a25811fe990ff2b01fc556feba5c2550977a3e1868924f7f461390c8e3c423fc",
 "parts_digest": "ac47d4e7554cc393",
 "preview": "examples/techniques/0240-roller-skate-box/image.png",
 "source": "https://brick.camp/entry/roller-skate-box/"
}]
```
