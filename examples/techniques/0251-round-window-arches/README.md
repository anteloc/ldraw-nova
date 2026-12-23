# Round 4 x 4 plate fills a circle between arches

![Round 4 x 4 plate fills a circle between arches](image.png)

- **Need:** a round disc or porthole set flush inside a flat wall
- **How it works:** One 1 x 6 arch on top and two 1 x 3 inverted arches below it meet around a circular opening. The 4 x 4 round plate stands on edge in that opening, studs facing forward; no stud holds it, it sits trapped in the fit of the curves.
- **Numbers:** Wall 6 studs wide (120 LDU), 1 stud deep, 96 LDU high; circle 80 LDU across with its centre 48 LDU above the wall base; plate face flush with the wall front.
- **Key parts:** 15254 thin-topped 1 x 6 x 2 arch forming the upper half of the circle; 18653 two inverted 1 x 3 x 2 arches forming the lower half; 60474 round 4 x 4 plate standing vertically as the disc
- **Mount:** The arch top has 6 free studs facing up; the inverted arches give the underside to stand on. The disc has studs facing forward for decoration.
- **Adapt:** Place inside longer walls, adding bricks on both sides. Keep the two arch halves and the 80 LDU circle. The disc colour or a printed or tiled face can vary.
- **Care:** Needs the newer 15254 arch; the older 3307 arch has a slightly different cutout and does not fit. The disc is not locked by any stud.

## Place it

```json
"assets": ["../../examples/techniques/0251-round-window-arches/model.mpd"]

{"id": "round-window-arches", "ref": "0251.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 0, 10]}}
```

Its colours: 0 Black, 71 Light_Bluish_Grey, 4 Red. Add `"recolour": {"0": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0251.ldr` | result | Small wall of arches with a vertical round plate filling its circular opening. | `"on": {"socket_at": [-10, 0, 10]}`; 6 undersides fit a host |

Source: [brick.camp 0251](https://brick.camp/entry/round-plate-in-arch-bricks/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0251",
 "title": "Round 4 x 4 plate fills a circle between arches",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a round disc or porthole set flush inside a flat wall. One 1 x 6 arch on top and two 1 x 3 inverted arches below it meet around a circular opening. The 4 x 4 round plate stands on edge in that opening, studs facing forward; no stud holds it, it sits trapped in the fit of the curves.",
 "aliases": ["technique:0251"],
 "families": ["technique", "rings"],
 "subjects": ["round window in a wall", "porthole", "circular emblem on a wall", "clock face in brickwork", "circle inside arches", "round sign set flush", "train or ship window"],
 "techniques": ["stud tilt 90", "circle"],
 "key_parts": ["15254", "18653", "60474"],
 "section": "0251.ldr",
 "model": "examples/techniques/0251-round-window-arches/model.mpd",
 "model_sha256": "5614e84ca88b3a150b07d25fc5534ca3db17265b5711a88796120ff10e887d75",
 "parts_digest": "58f997a680a9442a",
 "preview": "examples/techniques/0251-round-window-arches/image.png",
 "source": "https://brick.camp/entry/round-plate-in-arch-bricks/"
}]
```
