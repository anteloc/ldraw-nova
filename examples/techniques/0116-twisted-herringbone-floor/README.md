# Herringbone tile floor on a turned grid of jumpers

![Herringbone tile floor on a turned grid of jumpers](image.png)

- **Need:** a tiled floor in zigzag or herringbone at an odd angle
- **How it works:** Units of four jumpers pinwheeled around a 1 x 1 tile, plus single tiles between units, put the centre studs on a square grid turned from the baseplate. 1 x 2 tiles seated by one end on those studs turn freely into a herringbone.
- **Numbers:** Jumper stud grid pitch 31.62 LDU turned 18.43 degrees; unit lattice (60,20) and (-20,60) LDU. Tile long axes at 65 and -25 degrees to X. 16 units, 56 tiles 1 x 2.
- **Key parts:** 3794b jumper giving a centred stud on the turned grid; 3069b 1 x 2 tile of the zigzag, seated on one stud; 3070b 1 x 1 tile filling unit centres and gaps
- **Mount:** All jumper undersides lie on the ordinary stud grid, so the bed goes on one baseplate; the tiles are the top surface. Up is -Y.
- **Adapt:** Repeat the five-part unit by the lattice (60,20) and (-20,60) with one gap tile per unit. Each tile pivots on one stud, so the tile angle can change.
- **Care:** Each 1 x 2 tile turns on the one stud at its end, so its neighbours keep the angle. The baseplate under the jumpers is not modelled.

## Place it

```json
"assets": ["../../examples/techniques/0116-twisted-herringbone-floor/model.mpd"]

{"id": "twisted-herringbone-floor", "ref": "0116.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [50, 8, 100]}}
```

Its colours: 25 Orange, 4 Red, 14 Yellow, 36 Trans_Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0116.ldr` | result | Jumper bed covered with a turned herringbone of 1 x 2 tiles, part of them clear. | `"on": {"socket_at": [50, 8, 100]}`; 153 undersides fit a host |

Source: [brick.camp 0116](https://brick.camp/entry/zigzag-1x2-tiles-on-jumpers/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0116",
 "title": "Herringbone tile floor on a turned grid of jumpers",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a tiled floor in zigzag or herringbone at an odd angle. Units of four jumpers pinwheeled around a 1 x 1 tile, plus single tiles between units, put the centre studs on a square grid turned from the baseplate. 1 x 2 tiles seated by one end on those studs turn freely into a herringbone.",
 "aliases": ["technique:0116"],
 "families": ["technique", "surfaces"],
 "subjects": ["herringbone floor", "zigzag tiles", "angled paving", "twisted floor pattern", "cobbled street with mortar", "parquet floor", "diagonal brickwork texture", "25 degree tiling"],
 "techniques": [],
 "key_parts": ["3069b", "3070b", "3794b"],
 "section": "0116.ldr",
 "model": "examples/techniques/0116-twisted-herringbone-floor/model.mpd",
 "model_sha256": "2a29bf4cafb3fa215add3bf0cdf7403e4c5cd20b2dc3872ad5b362f6078743f5",
 "parts_digest": "d83c861552e48c08",
 "preview": "examples/techniques/0116-twisted-herringbone-floor/image.png",
 "source": "https://brick.camp/entry/zigzag-1x2-tiles-on-jumpers/"
}]
```
