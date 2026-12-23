# Flat sunburst ring of 120 plates on edge

![Flat sunburst ring of 120 plates on edge](image.png)

- **Need:** a large flat circle or sun pattern with 60 rays
- **How it works:** 1 x 6 and 1 x 4 plates stand on their edges as spokes, alternating every 3 degrees around one centre. The studs of each plate sit in the underside of the next; the shorter ones are set further out to fill the widening gaps.
- **Numbers:** 120 plates, 3 degrees apart; 60 of each length, 6 degrees per pair; 1 x 6 from radius 73 to 193 LDU, 1 x 4 from 153 to 233; about 24 studs across, 1 stud (20 LDU) high.
- **Key parts:** 3666 1 x 6 plates forming the inner rays; 3710 1 x 4 plates filling between them at the outer edge
- **Mount:** The ring lies flat with its studs pointing sideways into the gaps, so lay it on a smooth surface or trap it inside a frame.
- **Adapt:** More spokes and a smaller angle give a larger hole; keep the inner plate faces no closer than 8 LDU, one plate thickness.
- **Care:** The 3 degree turns use the play between studs and undersides, so the checks do not recognise the joints. The inner ends are packed to within a fraction of the plate thickness.

## Place it

```json
"assets": ["../../examples/techniques/0065-plate-edge-sunburst/model.mpd"]

{"id": "plate-edge-sunburst", "ref": "0065.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 25 Orange, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0065.ldr` | result | Flat ring of alternating long orange and short red plates on edge. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0065](https://brick.camp/entry/plate-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0065",
 "title": "Flat sunburst ring of 120 plates on edge",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a large flat circle or sun pattern with 60 rays. 1 x 6 and 1 x 4 plates stand on their edges as spokes, alternating every 3 degrees around one centre. The studs of each plate sit in the underside of the next; the shorter ones are set further out to fill the widening gaps.",
 "aliases": ["technique:0065"],
 "families": ["technique", "rings"],
 "subjects": ["sunburst pattern", "sun rays circle", "floor mosaic circle", "star with many points", "large flat ring", "turbine or fan face", "rose window", "radial spokes decoration"],
 "techniques": ["polygon 60", "circle", "star 60"],
 "key_parts": ["3666", "3710"],
 "section": "0065.ldr",
 "model": "examples/techniques/0065-plate-edge-sunburst/model.mpd",
 "model_sha256": "22141093f983c8c71d6bc1ad58801f75642a22332cc2621cb7faef5fbf185989",
 "parts_digest": "f555e0f576d92ad1",
 "preview": "examples/techniques/0065-plate-edge-sunburst/image.png",
 "source": "https://brick.camp/entry/plate-ring/"
}]
```
