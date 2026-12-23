# Two clip tiles kiss to face opposite ways

![Two clip tiles kiss to face opposite ways](image.png)

- **Need:** join two small pieces underside to underside, facing opposite directions
- **How it works:** Two 1 x 1 tiles with clip are placed clips toward each other, one upside down. The upper one is turned 90 degrees so the two U-shaped clips cross and push into each other, leaving an underside facing down and another facing up.
- **Numbers:** Upper tile flipped 180 degrees and turned 90 degrees; origins 11 LDU apart vertically; footprint 1 x 1 stud (20 x 20 LDU), about 3 plates high.
- **Key parts:** 12825 tile with clip; its clip crosses into the clip of the opposite tile
- **Mount:** The lower tile's underside faces down and takes a stud from below. The upper tile's underside faces up and can only take a stud pointing down into it. Neither face has studs.
- **Adapt:** Use as a tiny spacer or reverser; repeat side by side at 20 LDU pitch. Keep the upper clip at 90 degrees to the lower one.
- **Care:** The crossed clips occupy the same space between the tiles; no joint is recorded in the model, so it rests on friction.

## Place it

```json
"assets": ["../../examples/techniques/0093-kissing-clips/model.mpd"]

{"id": "kissing-clips", "ref": "0093 - kissing-clips.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [60, 8, 40]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0093 - exploded-clips.ldr` | exploded view | the two clip tiles pulled apart, showing the crossed clip directions | – |
| `0093 - kissing-clips.ldr` | result | the two clips pushed together, one tile upside down | `"on": {"socket_at": [60, 8, 40]}`; 1 underside fits a host |

Source: [brick.camp 0093](https://brick.camp/entry/clip-kiss/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0093",
 "title": "Two clip tiles kiss to face opposite ways",
 "kind": "technique",
 "scope": "construction",
 "lesson": "join two small pieces underside to underside, facing opposite directions. Two 1 x 1 tiles with clip are placed clips toward each other, one upside down. The upper one is turned 90 degrees so the two U-shaped clips cross and push into each other, leaving an underside facing down and another facing up.",
 "aliases": ["technique:0093"],
 "families": ["technique", "directions"],
 "subjects": ["connect two undersides", "studless both directions", "upside down connection in one stud", "clip to clip joint", "reverse stud direction tiny", "1x1 three plates high spacer", "bottom to bottom connector"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["12825"],
 "section": "0093 - kissing-clips.ldr",
 "model": "examples/techniques/0093-kissing-clips/model.mpd",
 "model_sha256": "918045db552db5cb9a520aed99c6eac8a68cb4e4bd59ce4a684d178409902be0",
 "parts_digest": "d2c72d9154ff7c62",
 "preview": "examples/techniques/0093-kissing-clips/image.png",
 "source": "https://brick.camp/entry/clip-kiss/"
}]
```
