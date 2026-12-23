# Join a brick to an inverted plate with cheese slopes

![Join a brick to an inverted plate with cheese slopes](image.png)

- **Need:** I need studs up and down with no visible joining parts
- **How it works:** Four cheese slopes lie on their sides inside the hollow of a 2x3 brick and reach into the hollow of an upside-down 2x3 plate. They wedge the two undersides together.
- **Numbers:** Studs tilted 180 deg. Brick plus plate 32 LDU tall (4 plates), 3 x 2 studs. Slopes sit 16 LDU either side of centre in X and Z. 6 parts.
- **Key parts:** 54200 cheese slope used sideways as a hidden key in both cavities; 3002 2x3 brick, studs up; 3021 2x3 plate, inverted, studs down
- **Mount:** -Y is up. The brick studs face up and the plate studs face down; build onto both.
- **Adapt:** The same hidden key can suit other matching brick and plate footprints with room for the slopes.
- **Care:** The slopes hold by wedging only; the checks do not recognise this as a joint.

## Place it

```json
"assets": ["../../examples/techniques/0012-cheese-slope-underside-joint/model.mpd"]

{"id": "cheese-slope-underside-joint", "ref": "0012 - cheesy-brick.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [60, -16, 41]}}
```

Its colours: 14 Yellow, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0012 - cheesy-brick.ldr` | result | Closed block: brick over inverted plate with four hidden slopes. | `"under": {"stud_at": [60, -16, 41]}`; 6 studs fit a host |
| `0012 - cheesy-brick-exploded.ldr` | exploded view | The same parts pulled apart to show the slopes. | – |

Source: [brick.camp 0012](https://brick.camp/entry/cheese-in-brick/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0012",
 "title": "Join a brick to an inverted plate with cheese slopes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I need studs up and down with no visible joining parts. Four cheese slopes lie on their sides inside the hollow of a 2x3 brick and reach into the hollow of an upside-down 2x3 plate. They wedge the two undersides together.",
 "aliases": ["technique:0012"],
 "families": ["technique", "directions"],
 "subjects": ["studs on top and bottom", "two undersides back to back", "SNOT 180 hidden", "reverse stud direction", "double sided brick", "upside down plate under brick", "hidden connection inside brick", "mirror building downwards"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3002", "3021", "54200"],
 "section": "0012 - cheesy-brick.ldr",
 "model": "examples/techniques/0012-cheese-slope-underside-joint/model.mpd",
 "model_sha256": "b9da0326de09dc0fddf2e0eac5c0ccb76c0fa0bb441efe93afbd622e36b62f51",
 "parts_digest": "559bbb9960d27054",
 "preview": "examples/techniques/0012-cheese-slope-underside-joint/image.png",
 "source": "https://brick.camp/entry/cheese-in-brick/"
}]
```
