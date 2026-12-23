# Two round bricks joined back to back on an axle

![Two round bricks joined back to back on an axle](image.png)

- **Need:** a round piece with studs on both top and bottom
- **How it works:** A short Technic axle goes through the cross holes of two 2 x 2 round bricks placed underside to underside. The axle holds them together, one studs up and one studs down.
- **Numbers:** Studs turned 180 degrees; 2 x 2 footprint; 48 LDU (2 bricks) tall between stud faces; axle 2 studs (40 LDU) long, hidden inside.
- **Key parts:** 3941 round bricks, one inverted, each gripping half the axle; 32062 2L axle that locks them together and aligned
- **Mount:** Four studs face up and four face down; either set plugs into the underside of another part.
- **Adapt:** Use a longer axle to add more round bricks in either direction; two halves must meet underside to underside to change direction.

## Place it

```json
"assets": ["../../examples/techniques/0068-axle-back-to-back-rounds/model.mpd"]

{"id": "axle-back-to-back-rounds", "ref": "0068 - axle-back-to-back-rounds.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-20, -2, -20]}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0068 - axle-back-to-back-rounds.ldr` | result | Upright and inverted round bricks on one axle, studs both ways. | `"under": {"stud_at": [-20, -2, -20]}`; 4 studs fit a host |
| `0068 - axle-back-to-back-rounds-exploded.ldr` | exploded view | The two bricks pulled apart to show the axle. | – |

Source: [brick.camp 0068](https://brick.camp/entry/brick-2x2-round-on-axle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0068",
 "title": "Two round bricks joined back to back on an axle",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a round piece with studs on both top and bottom. A short Technic axle goes through the cross holes of two 2 x 2 round bricks placed underside to underside. The axle holds them together, one studs up and one studs down.",
 "aliases": ["technique:0068"],
 "families": ["technique", "directions"],
 "subjects": ["studs on both top and bottom", "reverse stud direction", "double sided round brick", "barrel with studs both ends", "build downwards", "inverted column", "drum or wheel hub", "upside down building 180 degrees"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["32062", "3941"],
 "section": "0068 - axle-back-to-back-rounds.ldr",
 "model": "examples/techniques/0068-axle-back-to-back-rounds/model.mpd",
 "model_sha256": "d42841493aca6a70bfb250808bb6ec4a8cf7f7d83208bde65854c0407b477d28",
 "parts_digest": "9800fa093dcd2166",
 "preview": "examples/techniques/0068-axle-back-to-back-rounds/image.png",
 "source": "https://brick.camp/entry/brick-2x2-round-on-axle/"
}]
```
