# Technic brick clipped sideways onto headlight bricks

![Technic brick clipped sideways onto headlight bricks](image.png)

- **Need:** join two ground levels 4 LDU apart with a sideways brick
- **How it works:** A 1 x 2 Technic brick lies on its side and clips onto the front studs of two headlight bricks, its own studs facing forward and its hole upright. A jumper plate below puts its centre stud into that hole, tying the lower level to the headlight bricks.
- **Numbers:** Studs tilted 90 degrees; 4 LDU lift: the laid brick is flush with the top of the headlight bricks and 4 LDU above their bottom. Assembly 2 x 2 studs, 4 plates high, 4 parts.
- **Key parts:** 4070 headlight bricks offering two recessed side studs; 3700 laid-flat Technic brick bridging headlight studs and jumper; 3794b jumper whose centre stud enters the hole from below
- **Mount:** Headlight bricks stand on a plate; the jumper stands on a surface 4 LDU lower, such as a thin baseplate beside it. Two top studs and two front studs stay free.
- **Adapt:** Widen with more headlight bricks and longer Technic bricks. The jumper's surface must be 4 LDU below the base of the headlight bricks.

## Place it

```json
"assets": ["../../examples/techniques/0205-headlight-techbrick-offset/model.mpd"]

{"id": "headlight-techbrick-offset", "ref": "0205 - assembled.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-55, -4, -10]}}
```

Its colours: 14 Yellow, 4 Red, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0205 - assembled.ldr` | result | The four parts put together across the two ground levels. | `"on": {"socket_at": [-55, -4, -10]}`; 2 undersides fit a host |
| `0205 - parts-apart.ldr` | exploded view | Same four parts with the Technic brick pulled forward. | – |
| `3865.dat` | aid | Thin green baseplate, the lower level. | a part: `part 3865` lists its studs and undersides |
| `92438.dat` | aid | Tan 8 x 16 plate, its top 4 LDU higher. | a part: `part 92438` lists its studs and undersides |

Source: [brick.camp 0205](https://brick.camp/entry/headlight-techbrick-jumper-offset/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0205",
 "title": "Technic brick clipped sideways onto headlight bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "join two ground levels 4 LDU apart with a sideways brick. A 1 x 2 Technic brick lies on its side and clips onto the front studs of two headlight bricks, its own studs facing forward and its hole upright. A jumper plate below puts its centre stud into that hole, tying the lower level to the headlight bricks.",
 "aliases": ["technique:0205"],
 "families": ["technique", "offsets"],
 "subjects": ["join baseplate to plate", "different thickness edge", "sideways brick", "4 LDU height offset", "sturdy plates connection", "front facing studs", "bridge baseplate and raised floor"],
 "techniques": ["stud tilt 90", "stud lift 4"],
 "key_parts": ["3700", "3794b", "4070"],
 "section": "0205 - assembled.ldr",
 "model": "examples/techniques/0205-headlight-techbrick-offset/model.mpd",
 "model_sha256": "df4c2df69d950f23197ddeca1cb16563afddd0417ee6429cab7d4cbd9c6af43b",
 "parts_digest": "b7e73a275dcedd23",
 "preview": "examples/techniques/0205-headlight-techbrick-offset/image.png",
 "source": "https://brick.camp/entry/headlight-techbrick-jumper-offset/"
}]
```
