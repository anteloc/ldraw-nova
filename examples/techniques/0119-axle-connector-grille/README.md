# Woven grille of axle connectors and axles

![Woven grille of axle connectors and axles](image.png)

- **Need:** an open square grating or grille with a woven look
- **How it works:** Straight 180 degree connectors alternate direction in a checkerboard. Each axle 3 passes freely through the cross hole of one connector and pushes its ends into the connectors on both sides.
- **Numbers:** Node pitch 40 LDU (2 studs); 6 x 6 nodes, 36 connectors and 36 axles; 260 x 260 LDU, one stud thick. Repeat unit 80 x 80 LDU with 8 parts.
- **Key parts:** 32034 straight connector with cross hole, a woven node; 4519 axle 3 linking two nodes through the one between
- **Mount:** Axle ends and open connector ends round the rim can plug into Technic holes or more connectors.
- **Adapt:** Extend by repeating the 8-part unit every 80 LDU in either direction.

## Place it

```json
"assets": ["../../examples/techniques/0119-axle-connector-grille/model.mpd"]

{"id": "axle-connector-grille", "ref": "0119 - axle-connector-grille.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 71 Light_Bluish_Grey, 14 Yellow, 25 Orange. Add `"recolour": {"71": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0119 - axle-connector-grille.ldr` | result | Square grille of alternating connectors and axles. | see Mount: no free stud or underside that a host can reach |
| `0119 - part-samples.ldr` | aid | One connector and one axle shown alone. | – |

Source: [brick.camp 0119](https://brick.camp/entry/technic-axle-pin-connector-type2-grid/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0119",
 "title": "Woven grille of axle connectors and axles",
 "kind": "technique",
 "scope": "construction",
 "lesson": "an open square grating or grille with a woven look. Straight 180 degree connectors alternate direction in a checkerboard. Each axle 3 passes freely through the cross hole of one connector and pushes its ends into the connectors on both sides.",
 "aliases": ["technique:0119"],
 "families": ["technique", "surfaces"],
 "subjects": ["grille", "grating", "lattice screen", "fence panel", "woven mesh", "air vent", "prison bars", "floor drain", "Technic trellis"],
 "techniques": [],
 "key_parts": ["32034", "4519"],
 "section": "0119 - axle-connector-grille.ldr",
 "model": "examples/techniques/0119-axle-connector-grille/model.mpd",
 "model_sha256": "0a8c976d015ca00687bab5eded3a90ed5b6be15571c6b238c81da1bc8dd03a17",
 "parts_digest": "fffcefbd2271543c",
 "preview": "examples/techniques/0119-axle-connector-grille/image.png",
 "source": "https://brick.camp/entry/technic-axle-pin-connector-type2-grid/"
}]
```
