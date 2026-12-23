# Round ring from 2 x 2 bricks joined by single studs

![Round ring from 2 x 2 bricks joined by single studs](image.png)

- **Need:** a large round ring or hollow tower wall from basic bricks
- **How it works:** Every 2 x 2 brick points one diagonal at the centre and joins each neighbour by one side corner stud, so each joint can turn. Neighbouring columns alternate between a middle-layer brick and top plus bottom bricks, and 1 x 1 round bricks fill the outer corner studs.
- **Numbers:** 24 columns turned 15 degrees each; 12 repeated units of 6 parts (30 degrees); 72 parts; round bricks on a radius of about 121 LDU, 2 x 2 centres about 107; outer diameter about 270, inner about 157; 3 bricks (72 LDU) tall.
- **Key parts:** 3003 ring body, linked to neighbours by one corner stud each; 3062b fills the outer corner of each column and ties the layers on the outer circle
- **Mount:** Studs are free on top and undersides free below, but they sit at many angles, so attach through only a few of them. Studs up; the ring axis is vertical.
- **Adapt:** Add height by continuing the alternating layers upward. Keep the 15 degree turn between columns and the one-stud joints; other column counts change the diameter and the turn.
- **Care:** Single-stud joints let the ring flex until it is closed.

## Place it

```json
"assets": ["../../examples/techniques/0067-brick-star-ring/model.mpd"]

{"id": "brick-star-ring", "ref": "0067.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-0.071, 24, 19.753], "roll": 15.0}}
```

Its colours: 14 Yellow, 25 Orange, 4 Red, 335 Sand_Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0067.ldr` | result | Closed round ring, three bricks high, with a 24-point star outline. | `"on": {"socket_at": [-0.071, 24, 19.753], "roll": 15.0}`; 4 undersides fit a host; keep X -202 to 71, Z -50 to 222 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0067](https://brick.camp/entry/brick-2x2-brick-1x1-round-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0067",
 "title": "Round ring from 2 x 2 bricks joined by single studs",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a large round ring or hollow tower wall from basic bricks. Every 2 x 2 brick points one diagonal at the centre and joins each neighbour by one side corner stud, so each joint can turn. Neighbouring columns alternate between a middle-layer brick and top plus bottom bricks, and 1 x 1 round bricks fill the outer corner studs.",
 "aliases": ["technique:0067"],
 "families": ["technique", "rings"],
 "subjects": ["round tower", "large circle from bricks", "ring wall", "12 sided polygon", "star shaped ring", "castle turret", "well or fountain rim", "circular column", "30 degree segments", "gear like outline"],
 "techniques": ["polygon 12", "star 24"],
 "key_parts": ["3003", "3062b"],
 "section": "0067.ldr",
 "model": "examples/techniques/0067-brick-star-ring/model.mpd",
 "model_sha256": "0eced942cea86489ed7181f7716803caeafdea4ebcabdeeec742b8fafa49514e",
 "parts_digest": "3ac824901a7f7637",
 "preview": "examples/techniques/0067-brick-star-ring/image.png",
 "source": "https://brick.camp/entry/brick-2x2-brick-1x1-round-ring/"
}]
```
