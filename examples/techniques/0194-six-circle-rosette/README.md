# Six circles around a hexagonal plate

![Six circles around a hexagonal plate](image.png)

- **Need:** six round discs evenly spaced around a centre, like a flower
- **How it works:** Three round 2 x 2 tiles lock onto the three stud pads of a hexagonal 6 x 6 plate. Three round clip-on road signs clip to the bars on the edges between the pads, filling the other three places.
- **Numbers:** 6 discs at 60 degrees; disc diameter 40 LDU, centres on a radius of 40 so neighbours just touch; 7 parts.
- **Key parts:** 27255 hexagonal plate giving pads and edge bars at alternating 60 degrees; 14769 round tile on each stud pad; 30261 round road sign clipped to each edge bar
- **Mount:** The plate's central pin hole and underside are the ways to mount it; the disc faces point up, or forward when the plate is mounted sideways.
- **Adapt:** Swap colours, printed tiles or other 2 x 2 round parts. The six places must stay at radius 40 and 60 degrees apart.
- **Care:** The clipped signs sit lower than the tiles and are held only by their clips.

## Place it

```json
"assets": ["../../examples/techniques/0194-six-circle-rosette/model.mpd"]

{"id": "six-circle-rosette", "ref": "0194.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 71 Light_Bluish_Grey. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0194.ldr` | result | Hexagonal plate with three round tiles and three clip-on signs alternating. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0194](https://brick.camp/entry/circles-on-plate-6x6-hexagonal/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0194",
 "title": "Six circles around a hexagonal plate",
 "kind": "technique",
 "scope": "construction",
 "lesson": "six round discs evenly spaced around a centre, like a flower. Three round 2 x 2 tiles lock onto the three stud pads of a hexagonal 6 x 6 plate. Three round clip-on road signs clip to the bars on the edges between the pads, filling the other three places.",
 "aliases": ["technique:0194"],
 "families": ["technique", "rings"],
 "subjects": ["flower shape", "rosette", "six round lights", "revolver cylinder", "thruster cluster", "honeycomb of circles", "hexagonal arrangement", "shield emblem"],
 "techniques": ["polygon 6"],
 "key_parts": ["14769", "27255", "30261"],
 "section": "0194.ldr",
 "model": "examples/techniques/0194-six-circle-rosette/model.mpd",
 "model_sha256": "45a1481be4aa778f30f1d4fb3dead49a97e01dbc65a60813762b8ef5314ea29e",
 "parts_digest": "2874ea194d77501a",
 "preview": "examples/techniques/0194-six-circle-rosette/image.png",
 "source": "https://brick.camp/entry/circles-on-plate-6x6-hexagonal/"
}]
```
