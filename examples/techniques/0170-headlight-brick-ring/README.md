# Forty headlight bricks make a smooth ring

![Forty headlight bricks make a smooth ring](image.png)

- **Need:** a large round ring or wheel rim from small bricks
- **How it works:** Forty 1x1 headlight bricks are set side by side, each turned 9 degrees from the last, studs pointing to the centre. The recessed face of each headlight brick gives the inner side room to close up, so the bricks bend into a circle with their backs almost touching at the outside.
- **Numbers:** 40 sides, 9 degrees per brick. Outer diameter about 260 LDU (13 studs), inner about 212 LDU at the stud faces; ring 20 LDU thick.
- **Key parts:** 4070 headlight brick whose recessed side lets neighbours angle toward each other
- **Mount:** Studs point inward and the undersides outward. The front and back faces of the ring are flat.
- **Adapt:** Keep every brick facing the same way round. Fewer bricks would force a tighter curve than the recess allows.
- **Care:** No brick is joined to the next by a stud or clip; they only touch, so the ring needs a frame or surrounding support.

## Place it

```json
"assets": ["../../examples/techniques/0170-headlight-brick-ring/model.mpd"]

{"id": "headlight-brick-ring", "ref": "0170 - forty-brick-ring.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, 8, 50]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0170 - forty-brick-ring.ldr` | result | A vertical ring of 40 headlight bricks in alternating colours. | `"on": {"socket_at": [0, 8, 50]}`; 1 underside fits a host; keep X -10 to 10, Z -31 to 50 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `4070.dat` | segment | One headlight brick in the middle, tilted to show its shape. | a part: `part 4070` lists its studs and undersides |

Source: [brick.camp 0170](https://brick.camp/entry/headlight-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0170",
 "title": "Forty headlight bricks make a smooth ring",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a large round ring or wheel rim from small bricks. Forty 1x1 headlight bricks are set side by side, each turned 9 degrees from the last, studs pointing to the centre. The recessed face of each headlight brick gives the inner side room to close up, so the bricks bend into a circle with their backs almost touching at the outside.",
 "aliases": ["technique:0170"],
 "families": ["technique", "rings"],
 "subjects": ["big circle", "round window frame", "wheel or tyre outline", "portal or stargate ring", "clock face rim", "curved ring from 1x1 bricks", "rose window", "ferris wheel rim"],
 "techniques": ["polygon 40", "circle"],
 "key_parts": ["4070"],
 "section": "0170 - forty-brick-ring.ldr",
 "model": "examples/techniques/0170-headlight-brick-ring/model.mpd",
 "model_sha256": "8abc28549a9c6492349f2becafe66424a37633f6be30df35d7c4348d2f91d7d8",
 "parts_digest": "b2cbde49f572292e",
 "preview": "examples/techniques/0170-headlight-brick-ring/image.png",
 "source": "https://brick.camp/entry/headlight-ring/"
}]
```
