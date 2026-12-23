# Inverted cone shaft plugs into another cone

![Inverted cone shaft plugs into another cone](image.png)

- **Need:** Join two 1 x 1 cones with studs up and down
- **How it works:** The thin shaft under an inverted 1 x 1 cone pushes down into a second cone turned upside down, reaching into its hollow stud. One cone keeps its stud up and the other points its stud down.
- **Numbers:** 180 degree stud reversal. 1 x 1 stud footprint, 36 LDU between the two stud faces, 40 LDU (5 plates) from the upper stud face to the tip of the lower stud.
- **Key parts:** 11610 inverted cone whose shaft is the connector; 59900 upside-down cone that receives the shaft
- **Mount:** A hollow stud faces up and a stud faces down; the sides are round and have no connection.
- **Adapt:** Stack into spindles, lamps or posts. Change colours freely; the 36 LDU stud-face spacing stays.
- **Care:** The stud faces are 4.5 plates apart, not a whole number of plates.

## Place it

```json
"assets": ["../../examples/techniques/0146-cone-shaft-double-stud/model.mpd"]

{"id": "cone-shaft-double-stud", "ref": "0146 - joined-cones.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [0, 0, 0]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0146 - joined-cones.ldr` | result | Two cones plugged together, one stud up and one stud down. | `"under": {"stud_at": [0, 0, 0]}`; 1 stud fits a host |
| `0146 - separated-cones.ldr` | exploded view | The same two cones pulled apart to show the shaft. | – |

Source: [brick.camp 0146](https://brick.camp/entry/ice-cream-cone-in-hollow-stud/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0146",
 "title": "Inverted cone shaft plugs into another cone",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Join two 1 x 1 cones with studs up and down. The thin shaft under an inverted 1 x 1 cone pushes down into a second cone turned upside down, reaching into its hollow stud. One cone keeps its stud up and the other points its stud down.",
 "aliases": ["technique:0146"],
 "families": ["technique", "directions"],
 "subjects": ["spindle shaped post", "ice cream cone", "double cone ornament", "studs up and down 1x1", "baluster", "lamp or finial", "rocket nose and tail"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["11610", "59900"],
 "section": "0146 - joined-cones.ldr",
 "model": "examples/techniques/0146-cone-shaft-double-stud/model.mpd",
 "model_sha256": "34e529d0d0f520b8da4857e8a1ad3a34df82064a386267f6e0213951c6581149",
 "parts_digest": "a7b9913b18953a26",
 "preview": "examples/techniques/0146-cone-shaft-double-stud/image.png",
 "source": "https://brick.camp/entry/ice-cream-cone-in-hollow-stud/"
}]
```
