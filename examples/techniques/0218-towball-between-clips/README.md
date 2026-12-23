# Ball joint held between two clips

![Ball joint held between two clips](image.png)

- **Need:** hold a ball-ended bar in a plate with two clips
- **How it works:** The ball of a 2L bar sits in the gap between the two horizontal clips of a 1 x 2 plate, which pinch it from both sides. The bar sticks straight out from the plate's edge.
- **Numbers:** Bar origin 31 LDU out from the plate centre and 2 LDU below the plate top; overall about 3 x 2 studs, 2 plates high.
- **Key parts:** 22484 bar with a ball end; the ball is the gripped part; 60470a 1 x 2 plate whose two clips pinch the ball
- **Mount:** The plate's two studs and its underside are free, studs up; the free end of the bar points away from the plate and takes a clip or a bar holder.
- **Adapt:** Use it where a bar must leave a plate edge at mid-clip height; turn or tilt the bar about the ball, keeping the ball centred between the clips.
- **Care:** Not a standard connection: the ball is gripped by the sides of the clips, not inside a socket; the ball is drawn 0.7 LDU into the plate.

## Place it

```json
"assets": ["../../examples/techniques/0218-towball-between-clips/model.mpd"]

{"id": "towball-between-clips", "ref": "0218.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 7 Light_Grey, 14 Yellow. Add `"recolour": {"7": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0218.ldr` | result | Ball-ended bar pinched between the two clips of a plate. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0218](https://brick.camp/entry/towball-between-clips/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0218",
 "title": "Ball joint held between two clips",
 "kind": "technique",
 "scope": "construction",
 "lesson": "hold a ball-ended bar in a plate with two clips. The ball of a 2L bar sits in the gap between the two horizontal clips of a 1 x 2 plate, which pinch it from both sides. The bar sticks straight out from the plate's edge.",
 "aliases": ["technique:0218"],
 "families": ["technique", "mechanisms"],
 "subjects": ["ball held by clips", "adjustable antenna", "swivel rod on plate edge", "posable gun barrel", "lever in clips", "movable stalk", "clip ball joint", "thick U clip trick"],
 "techniques": [],
 "key_parts": ["22484", "60470a"],
 "section": "0218.ldr",
 "model": "examples/techniques/0218-towball-between-clips/model.mpd",
 "model_sha256": "4e6561e0dbb4b3577eef23550f81d097c6a71e3108c42ac57194055ab9cc306c",
 "parts_digest": "7747fd066095a0d5",
 "preview": "examples/techniques/0218-towball-between-clips/image.png",
 "source": "https://brick.camp/entry/towball-between-clips/"
}]
```
