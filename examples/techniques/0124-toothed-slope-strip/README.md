# Interlocking sideways slopes making a toothed strip

![Interlocking sideways slopes making a toothed strip](image.png)

- **Need:** two-colour zigzag or diagonal-toothed band built from slopes
- **How it works:** Slopes and inverted slopes lie on their sides in two chains, studs pointing along the strip, with 1 x 1 plates as spacers. One chain starts on a headlight brick and the other on a side-stud brick, so they are offset by 4 LDU and the diagonal faces of the two chains line up and interlock.
- **Numbers:** Strip 3 studs (60 LDU) wide, 20 LDU thick; chain offset 4 LDU. Short teeth: 45 degree slopes 24 LDU long, plate 8 LDU, pitch 56 LDU per chain, assembled part about 160 LDU long. Long teeth: 75 degree slopes 72 LDU long, pitch 152 LDU per chain.
- **Key parts:** 4070 headlight brick that starts one chain 4 LDU back; 87087 brick with side stud that starts the other chain flush; 3040b 45 degree slope forming teeth; 3665a inverted 45 degree slope that continues the chain; 4460b 75 degree slope for long shallow teeth; 2449 inverted 75 degree slope partnering it; 3024 1 x 1 plate spacer between slopes
- **Mount:** The start bricks have free studs on top and free undersides; the far ends of the chains show free studs pointing along the strip. The slope sides face up and make the pattern.
- **Adapt:** Lengthen by repeating slopes, inverted slopes and plates in each chain. Keep the 4 LDU offset between the chains; swap 45 for 75 degree slopes for longer teeth.
- **Care:** The author warns of stress: the fit may strain parts.

## Place it

```json
"assets": ["../../examples/techniques/0124-toothed-slope-strip/model.mpd"]

{"id": "toothed-slope-strip", "ref": "0124 - short-tooth-strip.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, 24, 9]}}
```

Its colours: 4 Red, 25 Orange, 14 Yellow, 71 Light_Bluish_Grey, 72 Dark_Bluish_Grey. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0124 - short-tooth-strip.ldr` | result | Assembled 3-wide band of 45 degree slope teeth with its three start bricks. | `"on": {"socket_at": [0, 24, 9]}`; 3 undersides fit a host |
| `0124 - short-tooth-pieces.ldr` | exploded view | The same band continued with parts pulled apart to show each shape. | – |
| `0124 - long-tooth-strip.ldr` | variant | Band with 75 degree slopes giving long shallow diagonals. | `"on": {"socket_at": [20, 24, -111]}`; 3 undersides fit a host |
| `0124 - long-tooth-pieces.ldr` | exploded view | Further long slopes and plates shown pulled apart. | – |
| `4070.dat` | aid | Headlight brick shown in 3D to identify the offset starter. | a part: `part 4070` lists its studs and undersides |
| `87087.dat` | aid | Brick with one side stud shown in 3D, the flush starter. | a part: `part 87087` lists its studs and undersides |

Source: [brick.camp 0124](https://brick.camp/entry/slopes-toothed-pattern/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0124",
 "title": "Interlocking sideways slopes making a toothed strip",
 "kind": "technique",
 "scope": "construction",
 "lesson": "two-colour zigzag or diagonal-toothed band built from slopes. Slopes and inverted slopes lie on their sides in two chains, studs pointing along the strip, with 1 x 1 plates as spacers. One chain starts on a headlight brick and the other on a side-stud brick, so they are offset by 4 LDU and the diagonal faces of the two chains line up and interlock.",
 "aliases": ["technique:0124"],
 "families": ["technique", "surfaces"],
 "subjects": ["zigzag stripe", "diagonal roof pieces lining up", "sawtooth border", "interlocking triangles band", "two colour chevron trim", "dragon teeth edge", "hazard stripes", "diagonal panel lines on hull"],
 "techniques": [],
 "key_parts": ["2449", "3024", "3040b", "3665a", "4070", "4460b", "87087"],
 "section": "0124 - short-tooth-strip.ldr",
 "model": "examples/techniques/0124-toothed-slope-strip/model.mpd",
 "model_sha256": "1af8a6bea0ce01dbfc5a8f45864d17ff74bdeb38526b36da0173567a64bec2e7",
 "parts_digest": "a93887cd1f8d7a6e",
 "preview": "examples/techniques/0124-toothed-slope-strip/image.png",
 "source": "https://brick.camp/entry/slopes-toothed-pattern/"
}]
```
