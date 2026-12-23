# Interlocked brackets make a square SNOT corner

![Interlocked brackets make a square SNOT corner](image.png)

- **Need:** right-angle corner of two upright plates locked with brackets
- **How it works:** Two 1 x 2 - 2 x 2 brackets sit at different heights across the corner of two upright 2 x 4 plates. Each bracket takes two studs of one plate into its underside and puts two of its own studs into the underside of the other, with the roles swapped between the two.
- **Numbers:** 90 degrees. Plates 2 x 4, standing 80 LDU tall. Brackets 40 LDU apart in height. Corner footprint 52 x 52 LDU without studs.
- **Key parts:** 44728 bracket that wraps the corner and links the two plates; 3020 the two upright walls at right angles
- **Mount:** The studs of both walls that the brackets leave uncovered, and the bracket studs, face outward in two directions. Plates stand with the 4-stud side upright.
- **Adapt:** For a taller corner repeat the alternating bracket pair every 80 LDU. Keep the two brackets facing different walls.

## Place it

```json
"assets": ["../../examples/techniques/0214-bracket-corner/model.mpd"]

{"id": "bracket-corner", "ref": "0214.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-5.5, -11.5, -27], "stud_axis": "-Z"}}
```

Its colours: 4 Red, 14 Yellow. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0214.ldr` | result | Two upright plates joined at right angles by two brackets. | `"under": {"stud_at": [-5.5, -11.5, -27], "stud_axis": "-Z"}`; 2 studs fit a host |

Source: [brick.camp 0214](https://brick.camp/entry/brackets-interlocking-with-plates/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0214",
 "title": "Interlocked brackets make a square SNOT corner",
 "kind": "technique",
 "scope": "construction",
 "lesson": "right-angle corner of two upright plates locked with brackets. Two 1 x 2 - 2 x 2 brackets sit at different heights across the corner of two upright 2 x 4 plates. Each bracket takes two studs of one plate into its underside and puts two of its own studs into the underside of the other, with the roles swapped between the two.",
 "aliases": ["technique:0214"],
 "families": ["technique", "directions"],
 "subjects": ["SNOT corner", "90 degree corner", "studs on two sides", "sideways building corner", "locking bracket joint", "square column facing out", "smooth corner wall"],
 "techniques": ["stud tilt 90"],
 "key_parts": ["3020", "44728"],
 "section": "0214.ldr",
 "model": "examples/techniques/0214-bracket-corner/model.mpd",
 "model_sha256": "0c044aa4e5da7e0fa9e9f5cb9f1b16e570c5d96ad9c90a2c6069c723291399d0",
 "parts_digest": "ba14e9c21672a991",
 "preview": "examples/techniques/0214-bracket-corner/image.png",
 "source": "https://brick.camp/entry/brackets-interlocking-with-plates/"
}]
```
