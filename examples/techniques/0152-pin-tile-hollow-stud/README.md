# Pin tile in hollow stud gives sockets both ways

![Pin tile in hollow stud gives sockets both ways](image.png)

- **Need:** A one-stud spacer that accepts studs from above and below
- **How it works:** The pin on top of a round 1x1 tile pushes into the hollow stud of a round 1x1 plate turned upside down. Both outer faces are then undersides that accept a stud, facing opposite ways.
- **Numbers:** Turned 180 degrees. 1 x 1 stud footprint, 24 LDU (one brick) high; the two facing sides are 8 LDU apart.
- **Key parts:** 20482 round tile with a pin on top and a stud socket underneath; 85861 round plate with open stud, turned over to take the pin
- **Mount:** Push one stud into the bottom underside and another into the top underside, from parts facing opposite ways.
- **Adapt:** Put it between a studs-up base and an upside-down assembly; several side by side give more grip.
- **Care:** Both parts are round, so the joint can turn.

## Place it

```json
"assets": ["../../examples/techniques/0152-pin-tile-hollow-stud/model.mpd"]

{"id": "pin-tile-hollow-stud", "ref": "0152 - pin-tile-pair.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, 8, 0]}}
```

Its colours: 7 Light_Grey, 15 White. Add `"recolour": {"7": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0152 - pin-tile-pair.ldr` | result | Round tile with its pin inside an upside-down round plate. | `"on": {"socket_at": [0, 8, 0]}`; 1 underside fits a host |
| `0152 - pin-tile-pair-exploded.ldr` | exploded view | The same tile and plate pulled apart to show pin and hole. | – |

Source: [brick.camp 0152](https://brick.camp/entry/tile-1x1-with-pin-in-hollow-stud/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0152",
 "title": "Pin tile in hollow stud gives sockets both ways",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A one-stud spacer that accepts studs from above and below. The pin on top of a round 1x1 tile pushes into the hollow stud of a round 1x1 plate turned upside down. Both outer faces are then undersides that accept a stud, facing opposite ways.",
 "aliases": ["technique:0152"],
 "families": ["technique", "directions"],
 "subjects": ["studs facing each other", "upside down building", "sockets on both ends", "pin and hollow stud", "small round spacer", "hanging part", "one stud column reversed"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["20482", "85861"],
 "section": "0152 - pin-tile-pair.ldr",
 "model": "examples/techniques/0152-pin-tile-hollow-stud/model.mpd",
 "model_sha256": "42e8436c2312b56740700b3aac0040621f1e3ca15b1853e1a14a1a167af464d5",
 "parts_digest": "75bd416a5110f59e",
 "preview": "examples/techniques/0152-pin-tile-hollow-stud/image.png",
 "source": "https://brick.camp/entry/tile-1x1-with-pin-in-hollow-stud/"
}]
```
