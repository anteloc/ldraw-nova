# Hexagonal column from stacked Technic bricks

![Hexagonal column from stacked Technic bricks](image.png)

- **Need:** a six sided column or tower with studded faces
- **How it works:** Four layers of 1 x 2 Technic bricks lie on their sides, each layer turned 60 degrees from the last around a central axis. A 1 x 1 brick with side studs in layers two and four plugs its vertical studs into the Technic holes above and below and its side studs into the neighbouring bricks, and six 2 x 4 plates on the outward studs form the faces.
- **Numbers:** 6 sides at 60 degrees. Layer pitch 20 LDU, 4 layers, 80 LDU (4 studs) high. About 84 LDU across the flats to the plate faces. Each face is 40 LDU wide, leaving a V gap of about 8 LDU at each outer edge.
- **Key parts:** 3700 1 x 2 Technic brick, holds a face on its studs and takes a stud in its hole; 4733 1 x 1 brick with studs on four sides, the hub that sets the 60 degree turns; 3020 2 x 4 plate, one hexagon face standing upright
- **Mount:** Every face carries free studs pointing outward. The top has the hub stud face and Technic holes, and the column stands upright with its layers horizontal.
- **Adapt:** Repeat the four-layer sequence to make the column taller and use longer face plates to span it. Keep the 20 LDU layer pitch and the 60 degree turns.
- **Care:** The faces and inner bricks are at 60 degrees to the stud grid; attach the column through a single central point or a turned base.

## Place it

```json
"assets": ["../../examples/techniques/0228-hexagon-technic-column/model.mpd"]

{"id": "hexagon-technic-column", "ref": "0228.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [0.049, -79.75, 0.985]}}
```

Its colours: 14 Yellow, 2 Green, 0 Black. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0228.ldr` | result | Upright six sided column with a studded 2 x 4 plate on every face. | `"under": {"stud_at": [0.049, -79.75, 0.985]}`; 1 stud fits a host |

Source: [brick.camp 0228](https://brick.camp/entry/technic-brick-1x2-stacked-hexagonal/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0228",
 "title": "Hexagonal column from stacked Technic bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a six sided column or tower with studded faces. Four layers of 1 x 2 Technic bricks lie on their sides, each layer turned 60 degrees from the last around a central axis. A 1 x 1 brick with side studs in layers two and four plugs its vertical studs into the Technic holes above and below and its side studs into the neighbouring bricks, and six 2 x 4 plates on the outward studs form the faces.",
 "aliases": ["technique:0228"],
 "families": ["technique", "rings"],
 "subjects": ["hexagonal tower", "six sided column", "hexagon with plates that line up", "60 degree angles", "polygon pillar", "round turret or chimney", "hex nut or bolt head", "lighthouse shaft"],
 "techniques": ["stud tilt 60", "polygon 6"],
 "key_parts": ["3020", "3700", "4733"],
 "section": "0228.ldr",
 "model": "examples/techniques/0228-hexagon-technic-column/model.mpd",
 "model_sha256": "82d3e13bbbcfb373f8cf10d19638383375a0ce765bd08538a9a0e6edd3bb5a07",
 "parts_digest": "ab61514da864a5b8",
 "preview": "examples/techniques/0228-hexagon-technic-column/image.png",
 "source": "https://brick.camp/entry/technic-brick-1x2-stacked-hexagonal/"
}]
```
