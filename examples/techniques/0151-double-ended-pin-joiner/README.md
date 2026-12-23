# Pin joiner holds studs both ways on one axis

![Pin joiner holds studs both ways on one axis](image.png)

- **Need:** A thin round post with connections facing both up and down
- **How it works:** A half pin with a stud end pushes into each end of a round pin joiner, leaving one stud sticking out at each end in opposite directions. The same joiner also accepts the studs of two 1x1 plates, one from each end, whose undersides then face opposite ways.
- **Numbers:** Studs turned 180 degrees. The joiner is 40 LDU long and one stud wide; with half pins the stud tips are 48 LDU apart. With 1x1 plates on both ends the stack is 56 LDU high.
- **Key parts:** 62462 round pin joiner with a slot, the body of the post; 4274 half pin giving a stud at one end; 3024 1x1 plate plugged stud-first into a joiner end
- **Mount:** With half pins, one stud is free at each end, pointing opposite ways. With plates, one underside socket is free at each end.
- **Adapt:** Use a half pin at one end and a plate at the other to mix connections; chain joiners and pins to lengthen the post.
- **Care:** Round parts can turn about the axis.

## Place it

```json
"assets": ["../../examples/techniques/0151-double-ended-pin-joiner/model.mpd"]

{"id": "double-ended-pin-joiner", "ref": "0151 - joiner-with-stud-pins.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [37, -36, 44]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0151 - joiner-with-stud-pins.ldr` | result | Joiner with a half pin in each end, studs facing up and down. | `"under": {"stud_at": [37, -36, 44]}`; 1 stud fits a host |
| `0151 - joiner-pins-exploded.ldr` | exploded view | Joiner and two half pins pulled apart along the axis. | – |
| `0151 - joiner-with-plates.ldr` | variant | Joiner with a clear 1x1 plate plugged into each end, undersides outward. | `"on": {"socket_at": [64, 12, 76]}`; 1 underside fits a host |

Source: [brick.camp 0151](https://brick.camp/entry/technic-pin-connector-round/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0151",
 "title": "Pin joiner holds studs both ways on one axis",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A thin round post with connections facing both up and down. A half pin with a stud end pushes into each end of a round pin joiner, leaving one stud sticking out at each end in opposite directions. The same joiner also accepts the studs of two 1x1 plates, one from each end, whose undersides then face opposite ways.",
 "aliases": ["technique:0151"],
 "families": ["technique", "directions"],
 "subjects": ["studs on both ends", "upside down connection", "double ended stud post", "thin round column", "reverse stud direction", "pipe or antenna segment", "one stud wide pillar"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3024", "4274", "62462"],
 "section": "0151 - joiner-with-stud-pins.ldr",
 "model": "examples/techniques/0151-double-ended-pin-joiner/model.mpd",
 "model_sha256": "cfce751142a9ea1a29705cd308c9fd1494b77021a5b5646459e6444dcafa39ea",
 "parts_digest": "ae03d8ba3ec35880",
 "preview": "examples/techniques/0151-double-ended-pin-joiner/image.png",
 "source": "https://brick.camp/entry/technic-pin-connector-round/"
}]
```
