# 45 degree stripe square in a brick frame

![45 degree stripe square in a brick frame](image.png)

- **Need:** a diagonal stripe or tilted panel inside a wall
- **How it works:** Two 2 x 1 double slopes are placed base to base with a 1 x 2 plate between them and turned 45 degrees. Their slope faces then lie square inside a 2 stud wide window in a small frame, with the plate showing as a diagonal stripe.
- **Numbers:** 45 degrees; window 40 x 40 LDU; diagonal stack 24 + 8 + 24 = 56 LDU against a window diagonal of 56.57; frame 4 studs wide, 1 deep, 8 plates tall.
- **Key parts:** 3044b the two halves of the square, their 45 degree faces lying flat against the frame; 3023b the diagonal stripe between the slopes; 3069b smooth sill under the tilted square; 3710 top and bottom of the frame; 3005 sides of the frame
- **Mount:** Build it into a wall as a section 1 x 4 studs and 8 plates tall: studs on top, underside free at the bottom.
- **Adapt:** Repeat windows side by side or mirror the diagonal for chevrons; keep the 40 LDU square opening.
- **Care:** The tilted square is held in by the frame; only one slope sits on the plate's studs.

## Place it

```json
"assets": ["../../examples/techniques/0222-slope-square-angled-plate/model.mpd"]

{"id": "slope-square-angled-plate", "ref": "0222.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-9.711, 37.482, 0]}}
```

Its colours: 0 Black, 4 Red, 14 Yellow. Add `"recolour": {"0": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0222.ldr` | result | Frame with a diagonal square of slopes and plate wedged in its window. | `"on": {"socket_at": [-9.711, 37.482, 0]}`; 4 undersides fit a host |

Source: [brick.camp 0222](https://brick.camp/entry/slope-2x1-double-square-with-angled-plate/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0222",
 "title": "45 degree stripe square in a brick frame",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a diagonal stripe or tilted panel inside a wall. Two 2 x 1 double slopes are placed base to base with a 1 x 2 plate between them and turned 45 degrees. Their slope faces then lie square inside a 2 stud wide window in a small frame, with the plate showing as a diagonal stripe.",
 "aliases": ["technique:0222"],
 "families": ["technique", "angles"],
 "subjects": ["diagonal stripe in wall", "hazard stripe", "warning sign panel", "tilted square window", "crossed timber pattern", "diagonal road sign", "45 degree plate in wall", "diorama detail"],
 "techniques": ["stud tilt 45"],
 "key_parts": ["3005", "3023b", "3044b", "3069b", "3710"],
 "section": "0222.ldr",
 "model": "examples/techniques/0222-slope-square-angled-plate/model.mpd",
 "model_sha256": "a63c3e180a0015b2e678ccb40aac7b93c4457012ef1b3d8802ee96310e9b8c79",
 "parts_digest": "f4f83d9e69011178",
 "preview": "examples/techniques/0222-slope-square-angled-plate/image.png",
 "source": "https://brick.camp/entry/slope-2x1-double-square-with-angled-plate/"
}]
```
