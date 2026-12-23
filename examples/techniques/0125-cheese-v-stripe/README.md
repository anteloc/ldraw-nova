# Two-colour V stripe inside a wall opening

![Two-colour V stripe inside a wall opening](image.png)

- **Need:** small two-colour diagonal pattern set flush into a brick wall
- **How it works:** Two cheese slopes stand on the bottom brick of a 2-wide opening and two more hang upside down above them, under a hinge top plate turned studs down. Upper and lower wedges nest diagonally, so the opening shows a two-colour V.
- **Numbers:** Opening 40 LDU wide and 24 LDU high (2 studs, 1 brick); each cheese slope 20 x 20 LDU; upper pair's base 21 LDU above the lower pair's base; wall 6 studs long, 3 bricks high; hinge plate reaches 1 stud behind the wall.
- **Key parts:** 54200 four 1 x 1 x 2/3 slopes: two upright and two inverted make the stripe; 6134 2 x 2 hinge top, upside down, above the upper slopes and reaching behind the wall
- **Mount:** Build into any wall: the bottom brick's studs carry the lower slopes, the top course has free studs, and the hinge fingers stick out behind.
- **Adapt:** Repeat openings or widen them in pairs of slopes; turn the pairs to give a single diagonal or a chevron. Keep the opening 1 brick high.
- **Care:** The upper slopes and hinge plate are squeezed into the opening and may rest on friction only.

## Place it

```json
"assets": ["../../examples/techniques/0125-cheese-v-stripe/model.mpd"]

{"id": "cheese-v-stripe", "ref": "0125 - striped-wall.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [11.942, 24, -5.249]}}
```

Its colours: 15 White, 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"15": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0125 - striped-wall.ldr` | result | Six-wide wall with the V stripe in its middle opening. | `"on": {"socket_at": [11.942, 24, -5.249]}`; 6 undersides fit a host |
| `0125 - striped-wall-back.ldr` | other view | The same wall turned around, showing the hinge plate behind. | – |

Source: [brick.camp 0125](https://brick.camp/entry/hinge-top-stripe-with-cheese-slopes/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0125",
 "title": "Two-colour V stripe inside a wall opening",
 "kind": "technique",
 "scope": "construction",
 "lesson": "small two-colour diagonal pattern set flush into a brick wall. Two cheese slopes stand on the bottom brick of a 2-wide opening and two more hang upside down above them, under a hinge top plate turned studs down. Upper and lower wedges nest diagonally, so the opening shows a two-colour V.",
 "aliases": ["technique:0125"],
 "families": ["technique", "surfaces"],
 "subjects": ["diagonal stripe in wall", "two colour chevron", "flush pattern in brickwork", "rescue livery stripe", "small V emblem", "tudor wall detail", "triangle mosaic window", "racing stripe on side"],
 "techniques": [],
 "key_parts": ["54200", "6134"],
 "section": "0125 - striped-wall.ldr",
 "model": "examples/techniques/0125-cheese-v-stripe/model.mpd",
 "model_sha256": "15a1b9a803dbd9cc40ca40b092579b9f01f07278b49c002ba0ed54e281b6f777",
 "parts_digest": "ca24d56de1f149b4",
 "preview": "examples/techniques/0125-cheese-v-stripe/image.png",
 "source": "https://brick.camp/entry/hinge-top-stripe-with-cheese-slopes/"
}]
```
