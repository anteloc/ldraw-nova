# Sixteen-sided column from rotated side-stud layers

![Sixteen-sided column from rotated side-stud layers](image.png)

- **Need:** smooth round column or tower with many flat sides
- **How it works:** Each layer is a 1 x 1 brick with studs on four sides carrying four arms of five 1 x 2 plates, with two 1 x 1 plates under it. Layers swivel on the single centre stud, each turned 22.5 degrees more, so arms point in 16 directions and 1 x 10 plates on the arm ends form the skin.
- **Numbers:** 16 sides, 22.5 degrees per layer, layer pitch 40 LDU, five layers 200 LDU high. Arms reach 50 LDU; skin outer face 58 LDU from the axis.
- **Key parts:** 4733 centre brick with studs on four sides; 3024 two 1 x 1 plates set the 40 LDU layer pitch and let the layer swivel; 3023b 1 x 2 plates stacked outward as arms; 4477 1 x 10 plates skinning each of the 16 sides
- **Mount:** It stands upright on one stud under its centre; the centre stud on top is free and skin studs face outward all round. Foot and skin end level, so put smooth tiles around that stud, for example around a jumper (87580): the skin then stands on them and a tall column cannot tip.
- **Adapt:** Add layers in the 0, 22.5, 45, 67.5 degree cycle and use longer skin plates to match 40 LDU per layer. For a smooth tower, skin the four layers of `layer-stack` with sixteen 1 x 8 tiles (4162), faces 58 LDU from the axis.
- **Care:** Most skin plates hang on a single arm end per direction and layers swivel until skinned. The title says dodecagon but the model has 16 sides.

## Place it

```json
"assets": ["../../examples/techniques/0057-sixteen-sided-column/model.mpd"]

{"id": "sixteen-sided-column", "ref": "0057 - sixteen-sided-column.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-160, 40, 20]}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0057 - layer-stack.ldr` | segment | Four layers at 0, 22.5, 45 and 67.5 degrees, without skin. | `"on": {"socket_at": [-10, 40, 170]}`; 1 underside fits a host; keep X -50 to 50, Z -50 to 50 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0057 - layer-exploded.ldr` | exploded view | One layer pulled apart: brick, two plates and four arms. | – |
| `0057 - sixteen-sided-column.ldr` | result | Five layers skinned with sixteen 1 x 10 plates. | `"on": {"socket_at": [-160, 40, 20]}`; 1 underside fits a host; keep X -61 to 61, Z -61 to 61 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0057](https://brick.camp/entry/plate-dodecagon-cylinder/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0057",
 "title": "Sixteen-sided column from rotated side-stud layers",
 "kind": "technique",
 "scope": "construction",
 "lesson": "smooth round column or tower with many flat sides. Each layer is a 1 x 1 brick with studs on four sides carrying four arms of five 1 x 2 plates, with two 1 x 1 plates under it. Layers swivel on the single centre stud, each turned 22.5 degrees more, so arms point in 16 directions and 1 x 10 plates on the arm ends form the skin.",
 "aliases": ["technique:0057"],
 "families": ["technique", "rings"],
 "subjects": ["round column", "cylinder tower", "water tower tank", "silo", "rocket body", "sixteen sided", "smooth round wall", "lighthouse", "pillar with studs outward"],
 "techniques": ["polygon 16", "circle"],
 "key_parts": ["3023b", "3024", "4477", "4733"],
 "section": "0057 - sixteen-sided-column.ldr",
 "model": "examples/techniques/0057-sixteen-sided-column/model.mpd",
 "model_sha256": "b255aa924a79aa6f3311602c589f36bd4bfcb46a16415107ed83e1256777eb36",
 "parts_digest": "5e4c79c287b834fb",
 "preview": "examples/techniques/0057-sixteen-sided-column/image.png",
 "source": "https://brick.camp/entry/plate-dodecagon-cylinder/"
}]
```
