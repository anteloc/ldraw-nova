# Small cube tiled smooth on all six faces

![Small cube tiled smooth on all six faces](image.png)

- **Need:** a tiny smooth cube with no studs showing on any side
- **How it works:** Four 1 x 1 bricks with studs on four sides form a checkerboard core: two upright on one diagonal of the upper half, two upside down on the other diagonal of the lower half. Each of the six 2 x 2 tiles clips onto two diagonal studs of one face, and the tiles are what hold the four bricks together.
- **Numbers:** Cube 56 LDU (7 plates) on every edge; core 40 x 40 x 40; faces are 40 x 40 tiles 8 thick, leaving an 8 x 8 notch along every edge; 4 bricks and 6 tiles.
- **Key parts:** 4733 core brick giving studs on the sides and top; two are inverted so studs also face down; 3068b smooth face that locks onto two studs and ties the bricks together
- **Mount:** A finished cube has no free studs or sockets, so it works as a loose block, crate or die. To mount it, leave one face tile off and attach by the two studs or undersides there.
- **Adapt:** Change tile colours or printed tiles per face. The core must stay 40 LDU each way for 2 x 2 tiles to fit flush; keep the diagonal up and down brick arrangement so every face gets two studs.
- **Care:** The four bricks are not joined to each other, only through the tiles, so keep at least the tiles that tie each brick.

## Place it

```json
"assets": ["../../examples/techniques/0188-tiled-mini-cube/model.mpd"]

{"id": "tiled-mini-cube", "ref": "0188 - tiled-cube.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 0 Black. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0188 - tiled-cube.ldr` | result | Finished cube with all six faces tiled. | see Mount: no free stud or underside that a host can reach |
| `0188 - opened-cube.ldr` | other view | The cube with three tiles left off to show the four-brick core. | – |

Source: [brick.camp 0188](https://brick.camp/entry/snot-cube-tiled/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0188",
 "title": "Small cube tiled smooth on all six faces",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a tiny smooth cube with no studs showing on any side. Four 1 x 1 bricks with studs on four sides form a checkerboard core: two upright on one diagonal of the upper half, two upside down on the other diagonal of the lower half. Each of the six 2 x 2 tiles clips onto two diagonal studs of one face, and the tiles are what hold the four bricks together.",
 "aliases": ["technique:0188"],
 "families": ["technique", "solids"],
 "subjects": ["small cube without studs", "smooth block all sides", "dice or crate", "studs facing every direction", "tiled box", "companion cube", "six sided smooth solid"],
 "techniques": ["polyhedron 6"],
 "key_parts": ["3068b", "4733"],
 "section": "0188 - tiled-cube.ldr",
 "model": "examples/techniques/0188-tiled-mini-cube/model.mpd",
 "model_sha256": "cd7d062c82d9803f9c447621f5ac03baf3d9e0a82d9b78ba67913400d56cbbf2",
 "parts_digest": "5d3137c66fa4249a",
 "preview": "examples/techniques/0188-tiled-mini-cube/image.png",
 "source": "https://brick.camp/entry/snot-cube-tiled/"
}]
```
