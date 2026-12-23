# Offset a surface in single LDU steps

![Offset a surface in single LDU steps](image.png)

- **Need:** I need to nudge a sideways face by 1, 2, 3... LDU
- **How it works:** Each column has a side-stud part with 1x1 plates on the side, combining three depths: the full face of an 87087, the recessed stud of a 4070 headlight brick, and the 3 LDU leg of a 42446 neck bracket behind a 1x1 brick. Plates and jumpers underneath set each column's position in whole or half studs. Together the front faces land at every value from 20 down to 0 LDU.
- **Numbers:** 21 columns at 20 LDU pitch (X -150 to 250), front face steps 1 LDU per column, Z = 20 at X -150 to Z = 0 at X 250. Studs tilted 90 deg. 42446 leg 3 LDU; 1x1 plate 8 LDU; jumper shift 10 LDU. Listed unit size 2 x 1 studs x 4 plates, 2 parts.
- **Key parts:** 4070 headlight brick, recessed side stud; 87087 1x1 brick with side stud, flush face; 42446 neck bracket adding a 3 LDU wall with a stud; 3005 1x1 brick backing the neck bracket; 3024 1x1 plates stacked sideways to form the stepped faces; 3023b 1x2 base plate, whole-stud positions; 3794b 1x2 jumper base, half-stud positions
- **Mount:** Columns stand on the base plates; the model drops those 43 LDU below, so raise them from Y 26 to Y -17 to seat them. Stepped faces and their studs face -Z; up is -Y.
- **Adapt:** Take only the column that gives the offset needed: offset = its front Z, from 0 to 20 LDU. Copy that column's parts and its base plate or jumper together.

## Place it

```json
"assets": ["../../examples/techniques/0038-one-ldu-steps/model.mpd"]

{"id": "one-ldu-steps", "ref": "0038 - ldu-staircase.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [70, -17, 30]}}
```

Its colours: 14 Yellow, 71 Light_Bluish_Grey, 15 White, 25 Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0038 - ldu-staircase.ldr` | result | 21 side-stud columns whose front faces step by 1 LDU each. | `"on": {"socket_at": [70, -17, 30]}`; 11 undersides fit a host; keep X -230 to 190, Z -30 to 40 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0038 - base-positioning-plates.ldr` | exploded view | Plates and jumpers drawn below the columns, showing each column's depth position. | – |

Source: [brick.camp 0038](https://brick.camp/entry/offset-ldu-steps/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0038",
 "title": "Offset a surface in single LDU steps",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I need to nudge a sideways face by 1, 2, 3... LDU. Each column has a side-stud part with 1x1 plates on the side, combining three depths: the full face of an 87087, the recessed stud of a 4070 headlight brick, and the 3 LDU leg of a 42446 neck bracket behind a 1x1 brick. Plates and jumpers underneath set each column's position in whole or half studs. Together the front faces land at every value from 20 down to 0 LDU.",
 "aliases": ["technique:0038"],
 "families": ["technique", "offsets"],
 "subjects": ["move a face by one LDU", "shift a sideways surface by 1 LDU", "1 LDU offset", "micro offset", "neck bracket 3 LDU", "headlight brick offset", "fine SNOT spacing", "gradual slope face", "jumper half stud", "very small steps", "fine offset", "nearly flat relief"],
 "techniques": ["stud tilt 90", "stud lift 1"],
 "key_parts": ["3005", "3023b", "3024", "3794b", "4070", "42446", "87087"],
 "section": "0038 - ldu-staircase.ldr",
 "model": "examples/techniques/0038-one-ldu-steps/model.mpd",
 "model_sha256": "c588a5a126a137a761cb8dffac64574b2f0d548b227204152e670b107a45ea60",
 "parts_digest": "9593c9fd99d4be67",
 "preview": "examples/techniques/0038-one-ldu-steps/image.png",
 "source": "https://brick.camp/entry/offset-ldu-steps/"
}]
```
