# Close a seven-sided ring with clip and bar hinges

![Close a seven-sided ring with clip and bar hinges](image.png)

- **Need:** I want a heptagon ring or wheel with domes facing the centre
- **How it works:** Each side is a 1x2 handle plate and a 1x2 clip plate side by side, sandwiched by stud connection between two 2x2 plates, with a dome on top. The handle bar of one side snaps into the clips of the next, so each joint swivels to the 360/7 degree turn and the closed loop holds the shape.
- **Numbers:** 7 sides; turn per joint 51.4 deg (studs tilted 51.4, 102.9, 154.3 deg). Hinge axis to hinge axis about 62 LDU. Ring centre to middle of a side about 64.4 LDU. Segment is 2x2 studs, 3 plates plus one dome brick. Overall about 8 x 2 x 8 studs. 5 parts per segment, 35 in the ring.
- **Key parts:** 48336 plate 1x2 with handle: bar side of each joint; 60470a plate 1x2 with clips: clip side of each joint; 3022 two 2x2 plates that lock the handle and clip plates into one rigid side; 30367a 2x2 dome on the inward studs, decoration
- **Mount:** Studs and domes face the ring centre and plate undersides face outward. The bottom segment (studs up, -y) can sit on four studs. In the model the ring stands vertically, with its axis horizontal and turned 45 deg to the x and z axes.
- **Adapt:** Use more or fewer segments for another polygon, setting each joint to 360/n deg. The dome can be replaced by other parts on the 2x2 studs, within the inner clearance. Widen the sandwich to lengthen the sides.
- **Care:** Angles and positions are rounded.

## Place it

```json
"assets": ["../../examples/techniques/0032-seven-sided-ring/model.mpd"]

{"id": "seven-sided-ring", "ref": "0032 - heptagon-ring.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-143, 16, -181.344], "roll": 45.0}}
```

Its colours: 14 Yellow, 25 Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0032 - heptagon-ring.ldr` | result | Seven 5-part segments in file order (0-4 is the bottom, level one), closed into a vertical ring. | `"on": {"socket_at": [-143, 16, -181.344], "roll": 45.0}`; 4 undersides fit a host |
| `0032 - single-segment-assembled.ldr` | segment | One segment built up, shown beside the ring. | `"on": {"socket_at": [-209, 16, -281]}`; 4 undersides fit a host |
| `0032 - single-segment-exploded.ldr` | exploded view | Same segment with its layers pulled apart vertically. | – |

Source: [brick.camp 0032](https://brick.camp/entry/clip-handle-dome-heptagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0032",
 "title": "Close a seven-sided ring with clip and bar hinges",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I want a heptagon ring or wheel with domes facing the centre. Each side is a 1x2 handle plate and a 1x2 clip plate side by side, sandwiched by stud connection between two 2x2 plates, with a dome on top. The handle bar of one side snaps into the clips of the next, so each joint swivels to the 360/7 degree turn and the closed loop holds the shape.",
 "aliases": ["technique:0032"],
 "families": ["technique", "rings"],
 "subjects": ["heptagon", "7 sided ring", "clip and bar polygon", "handle plate hinge", "round frame", "wheel of domes", "odd polygon", "wheel", "porthole"],
 "techniques": ["stud tilt 51", "stud tilt 103", "stud tilt 154", "polygon 7"],
 "key_parts": ["3022", "30367a", "48336", "60470a"],
 "section": "0032 - heptagon-ring.ldr",
 "model": "examples/techniques/0032-seven-sided-ring/model.mpd",
 "model_sha256": "78af35f9b6a3a204f03240a4183316c1af0f66bed02c8ea378577b97ca080979",
 "parts_digest": "4768d7ba28ccbcd3",
 "preview": "examples/techniques/0032-seven-sided-ring/image.png",
 "source": "https://brick.camp/entry/clip-handle-dome-heptagon/"
}]
```
