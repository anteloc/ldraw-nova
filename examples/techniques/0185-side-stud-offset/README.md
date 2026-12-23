# Offset a side stud by 4 LDU with two bricks

![Offset a side stud by 4 LDU with two bricks](image.png)

- **Need:** two studs 24 LDU apart instead of 20
- **How it works:** A 1x1 side-stud brick is laid on its back and pushed onto the side stud of an upright one. The laid brick's own side stud then points up, level with the upright brick's top stud but 24 LDU away.
- **Numbers:** Stud spacing 24 LDU instead of 20 (4 LDU extra), leaving a 4 LDU gap between two 1x1 plates. Footprint 1 stud wide by 48 LDU deep, 24 LDU high including the 4 LDU step below.
- **Key parts:** 87087 1x1 brick with stud on one side, used twice: upright and laid down
- **Mount:** Mount by the upright brick's underside. Two studs face up 24 LDU apart and one faces front.
- **Adapt:** Use wherever a second upward stud must sit 4 LDU further out; the same two bricks always give that shift.
- **Care:** The laid brick hangs on a single stud and its lower face is 4 LDU above the upright brick's underside.

## Place it

```json
"assets": ["../../examples/techniques/0185-side-stud-offset/model.mpd"]

{"id": "side-stud-offset", "ref": "0185.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, -10, 34]}}
```

Its colours: 47 Trans_Clear, 4 Red, 14 Yellow. Add `"recolour": {"47": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0185.ldr` | result | Two side-stud bricks giving two upward studs 24 LDU apart, clear plates showing the gap. | `"on": {"socket_at": [0, -10, 34]}`; 1 underside fits a host |

Source: [brick.camp 0185](https://brick.camp/entry/brick-1x1-with-side-stud-offset/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0185",
 "title": "Offset a side stud by 4 LDU with two bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "two studs 24 LDU apart instead of 20. A 1x1 side-stud brick is laid on its back and pushed onto the side stud of an upright one. The laid brick's own side stud then points up, level with the upright brick's top stud but 24 LDU away.",
 "aliases": ["technique:0185"],
 "families": ["technique", "offsets"],
 "subjects": ["offset between studs smaller than a plate", "gap smaller than a plate", "shift a stud 4 LDU", "non grid stud spacing", "side stud brick trick", "narrow slot between two plates", "fine alignment of detail"],
 "techniques": ["stud tilt 90", "stud shift 4"],
 "key_parts": ["87087"],
 "section": "0185.ldr",
 "model": "examples/techniques/0185-side-stud-offset/model.mpd",
 "model_sha256": "c2ad1e9a34972dd0314257c2749b2740fedb965a2b36e2d93f7221d01805944f",
 "parts_digest": "5f97c4bd0f389a42",
 "preview": "examples/techniques/0185-side-stud-offset/image.png",
 "source": "https://brick.camp/entry/brick-1x1-with-side-stud-offset/"
}]
```
