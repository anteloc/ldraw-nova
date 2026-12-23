# Technic connector gives studs facing up and down

![Technic connector gives studs facing up and down](image.png)

- **Need:** a small block with studs on two opposite faces
- **How it works:** The Technic pin connector with two studs has a stud on each of two opposite faces. A 1 x 1 plate pushed onto each gives an upward and a downward stud face, with the bush end sticking out sideways.
- **Numbers:** Connector block 20 LDU tall between its two stud faces; with a 1 x 1 plate on each side the body is 36 LDU (4.5 plates); stud axis 20 LDU from the part origin along the bush; part size about 2 x 1 x 1 studs; studs turned 180 degrees.
- **Key parts:** 3651 gives the two opposite studs and a sideways bush with a cross hole; 3024 shows the plate fitted above and below
- **Mount:** One stud faces up and one down; build onto both. The bush end with its cross hole points sideways and can take an axle.
- **Adapt:** Turn the connector so the two studs face sideways, or hang any stud-fitting part on either side. The 20 LDU block height stays fixed.

## Place it

```json
"assets": ["../../examples/techniques/0086-connector-double-stud/model.mpd"]

{"id": "connector-double-stud", "ref": "0086 - connector-double-stud.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [50, -34, 30]}}
```

Its colours: 25 Orange, 71 Light_Bluish_Grey. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0086 - connector-double-stud.ldr` | result | Connector with a 1 x 1 plate above and another upside down below. | `"under": {"stud_at": [50, -34, 30]}`; 1 stud fits a host |
| `3651.dat` | aid | The connector alone, shown for comparison. | a part: `part 3651` lists its studs and undersides |

Source: [brick.camp 0086](https://brick.camp/entry/technic-axle-pin-connector/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0086",
 "title": "Technic connector gives studs facing up and down",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small block with studs on two opposite faces. The Technic pin connector with two studs has a stud on each of two opposite faces. A 1 x 1 plate pushed onto each gives an upward and a downward stud face, with the bush end sticking out sideways.",
 "aliases": ["technique:0086"],
 "families": ["technique", "directions"],
 "subjects": ["studs on both top and bottom", "reverse stud direction small", "double sided stud connector", "build upwards and downwards from one point", "Technic to stud adapter", "upside down building link", "stud and axle joint"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3024", "3651"],
 "section": "0086 - connector-double-stud.ldr",
 "model": "examples/techniques/0086-connector-double-stud/model.mpd",
 "model_sha256": "eddc6c38e52e07e948de9426ec303aa71086639ae2ceeb1ed4448691ba66eef6",
 "parts_digest": "42a84dbcec4a7dcb",
 "preview": "examples/techniques/0086-connector-double-stud/image.png",
 "source": "https://brick.camp/entry/technic-axle-pin-connector/"
}]
```
