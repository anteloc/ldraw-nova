# Six-sided ring from six clip tiles

![Six-sided ring from six clip tiles](image.png)

- **Need:** a tiny hexagonal ring, wheel or nut around a centre
- **How it works:** Six 1 x 1 tiles with clips face inward around a 1 x 1 tile standing on edge in the middle, one every 60 degrees. Their clips reach to the centre and their hollow undersides face out.
- **Numbers:** Tiles at 60 degree steps. Top and bottom tiles have their faces 14 LDU from the centre, the four slanted ones about 17.4 LDU. About 20 LDU deep, 44 LDU high and 54 LDU wide.
- **Key parts:** 2555 one side of the hexagon, its clip pointing to the centre; 3070b upright core the clips gather around
- **Mount:** The outer faces show tile undersides, which can take a stud; the lowest side can sit on one stud. No studs point outward.
- **Adapt:** Recolour the sides or core. The 60 degree steps and six tiles fix the shape.
- **Care:** The hexagon is slightly flatter top to bottom than a regular one.

## Place it

```json
"assets": ["../../examples/techniques/0158-clip-tile-hexagon/model.mpd"]

{"id": "clip-tile-hexagon", "ref": "0158.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, 8, 0]}}
```

Its colours: 14 Yellow, 25 Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0158.ldr` | result | Six clip tiles forming a small hexagon around an upright red 1 x 1 tile. | `"on": {"socket_at": [0, 8, 0]}`; 1 underside fits a host; keep X -10 to 10, Z -27 to 27 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0158](https://brick.camp/entry/tile-1x1-with-clips-hexagonal/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0158",
 "title": "Six-sided ring from six clip tiles",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a tiny hexagonal ring, wheel or nut around a centre. Six 1 x 1 tiles with clips face inward around a 1 x 1 tile standing on edge in the middle, one every 60 degrees. Their clips reach to the centre and their hollow undersides face out.",
 "aliases": ["technique:0158"],
 "families": ["technique", "rings"],
 "subjects": ["small hexagon", "hexagonal ring", "tiny wheel or gear", "hex nut", "six sided lantern", "60 degree angle", "micro polygon decoration", "snowflake hub"],
 "techniques": ["stud tilt 60", "stud tilt 120", "stud tilt 180", "polygon 6"],
 "key_parts": ["2555", "3070b"],
 "section": "0158.ldr",
 "model": "examples/techniques/0158-clip-tile-hexagon/model.mpd",
 "model_sha256": "6f293ccc52daffad7e64e63891b35d3bcd6cc48b8414155b5ca991d75eca2b71",
 "parts_digest": "44d78d13c91efbfc",
 "preview": "examples/techniques/0158-clip-tile-hexagon/image.png",
 "source": "https://brick.camp/entry/tile-1x1-with-clips-hexagonal/"
}]
```
