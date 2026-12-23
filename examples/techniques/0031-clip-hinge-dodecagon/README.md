# 12-sided ring from clip and handle hinges

![12-sided ring from clip and handle hinges](image.png)

- **Need:** a round 12-sided ring, studs facing outward
- **How it works:** Each segment sandwiches a clip plate and a handle plate side by side between 2 x 2 plates, so it has two clips at one end and a bar handle at the other. The clips of one segment snap onto the handle of the next, and 12 of these hinges close into a ring only when every joint turns 30 degrees.
- **Numbers:** 12 sides, 30 degrees per joint; segment centres 59 LDU apart; across flats about 244 outside (plate faces) and 148 inside; 40 wide (2 studs); 5 parts per segment, 60 in all.
- **Key parts:** 48336 handle plate: the bar at one end of a segment; 60470a two-clip plate: snaps onto the next segment's bar; 3022 2 x 2 plates above and below, lock the clip and handle plates into one segment; 3003 2 x 2 brick on the inner face, thickens the wall
- **Mount:** Studs of the outer 2 x 2 plates face outward on all 12 sides; the bricks' undersides face inward and are free. The ring axis is horizontal, at 45 degrees to X and Z in the file.
- **Adapt:** Lengthen the tube by repeating rings side by side or using longer segments of equal width; keep the hinge spacing and 12 segments. Change the outer layers to decorate each face.
- **Care:** The clip and bar joints are hinges; the ring holds its shape only once all of them are closed.

## Place it

```json
"assets": ["../../examples/techniques/0031-clip-hinge-dodecagon/model.mpd"]

{"id": "clip-hinge-dodecagon", "ref": "0031 - clip-hinge-dodecagon.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-3.256, 0, -0.724], "roll": 45.0}}
```

Its colours: 14 Yellow, 25 Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0031 - clip-hinge-dodecagon.ldr` | result | Closed 12-sided ring of 12 equal segments hinged clip to handle. | `"under": {"stud_at": [-3.256, 0, -0.724], "roll": 45.0}`; 4 studs fit a host |
| `0031 - clip-hinge-dodecagon-segment-exploded.ldr` | exploded view | One segment pulled apart to show the layer order. | – |
| `0031 - clip-hinge-dodecagon-segment.ldr` | segment | One assembled segment: plate, clip and handle layer, plate and brick. | `"on": {"socket_at": [-109, 240, -141]}`; 4 undersides fit a host |

Source: [brick.camp 0031](https://brick.camp/entry/clip-handle-dodecagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0031",
 "title": "12-sided ring from clip and handle hinges",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a round 12-sided ring, studs facing outward. Each segment sandwiches a clip plate and a handle plate side by side between 2 x 2 plates, so it has two clips at one end and a bar handle at the other. The clips of one segment snap onto the handle of the next, and 12 of these hinges close into a ring only when every joint turns 30 degrees.",
 "aliases": ["technique:0031"],
 "families": ["technique", "rings"],
 "subjects": ["12 sided ring", "dodecagon", "round wheel rim with studs outward", "circular tube or tank section", "large circle from hinges", "30 degree segments", "rocket or fuselage hull ring", "round tower wall", "engine nacelle ring"],
 "techniques": ["polygon 12", "circle"],
 "key_parts": ["3003", "3022", "48336", "60470a"],
 "section": "0031 - clip-hinge-dodecagon.ldr",
 "model": "examples/techniques/0031-clip-hinge-dodecagon/model.mpd",
 "model_sha256": "e056f6e66187a7cd41c0667711eb4e7626558f17b2a71af4ef81559611f86833",
 "parts_digest": "571850ef25540317",
 "preview": "examples/techniques/0031-clip-hinge-dodecagon/image.png",
 "source": "https://brick.camp/entry/clip-handle-dodecagon/"
}]
```
