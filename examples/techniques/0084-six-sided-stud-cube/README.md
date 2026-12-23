# Small cube with studs on all six faces

![Small cube with studs on all six faces](image.png)

- **Need:** a tiny cube with studs facing out on every side
- **How it works:** Four 1 x 1 side-stud bricks fill a 2 x 2 x 2 stud core: two upright on one diagonal, two upside down on the other. The offset puts their side studs one stud pitch apart, so a 2 x 2 plate fits on every face.
- **Numbers:** Outer body 56 x 56 x 56 LDU (7 plates each way); core 40 x 40 x 40; upper and lower side studs 20 LDU apart in height; face plates 40 x 40, leaving 8 x 8 grooves along the edges; 10 parts.
- **Key parts:** 4733 core brick; two point up and two down, giving studs toward every face; 3022 face plate on each of the six sides
- **Mount:** Every face carries four studs, one of them pointing down. Attach by pushing any face plate's studs into the model, or by building onto any face.
- **Adapt:** Swap face plates for tiles or other 2 x 2 parts. Keep the diagonal checkerboard of up and down bricks, which sets the face studs on a 20 LDU grid.

## Place it

```json
"assets": ["../../examples/techniques/0084-six-sided-stud-cube/model.mpd"]

{"id": "six-sided-stud-cube", "ref": "0084 - six-sided-stud-cube.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-20, -40, -10]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0084 - six-sided-stud-cube.ldr` | result | Assembled cube with a 2 x 2 plate on each of its six faces. | `"under": {"stud_at": [-20, -40, -10]}`; 4 studs fit a host |
| `0084 - cube-exploded.ldr` | exploded view | The same ten parts pulled apart to show the core and face plates. | – |

Source: [brick.camp 0084](https://brick.camp/entry/snot-cube-plated/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0084",
 "title": "Small cube with studs on all six faces",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a tiny cube with studs facing out on every side. Four 1 x 1 side-stud bricks fill a 2 x 2 x 2 stud core: two upright on one diagonal, two upside down on the other. The offset puts their side studs one stud pitch apart, so a 2 x 2 plate fits on every face.",
 "aliases": ["technique:0084"],
 "families": ["technique", "solids"],
 "subjects": ["cube with studs on all sides", "small box studded every direction", "sideways building core", "block to attach things on six sides", "SNOT cube", "dice or crate shape with studs", "change stud direction down and sideways"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["3022", "4733"],
 "section": "0084 - six-sided-stud-cube.ldr",
 "model": "examples/techniques/0084-six-sided-stud-cube/model.mpd",
 "model_sha256": "e68a4e0b886ba13bfa785dec1e43f28a6012c7cb8a0824e2c0220ebe02bbda0f",
 "parts_digest": "566d02c9c2cc16ce",
 "preview": "examples/techniques/0084-six-sided-stud-cube/image.png",
 "source": "https://brick.camp/entry/snot-cube-plated/"
}]
```
