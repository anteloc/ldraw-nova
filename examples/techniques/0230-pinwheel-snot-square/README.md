# Pinwheel square with studs on five faces

![Pinwheel square with studs on five faces](image.png)

- **Need:** a small square core with studs on top and all sides
- **How it works:** Four 1 x 2 bricks with studs on several sides lie flat in a pinwheel. Each brick plugs the studs of one end into the underside of the next, so the four lock into a square whose remaining studs all face outward or up.
- **Numbers:** 4 x 4 studs (80 x 80 LDU), 1 stud (20 LDU) thick. 16 studs on top and 4 on each of the four sides; 90 degrees between faces. Each brick turned 90 degrees from the next.
- **Key parts:** 67329 1 x 2 x 1 2/3 brick with side and end studs, one quarter of the pinwheel
- **Mount:** Studs on the top and four sides are free to carry plates or tiles. The bottom face has no studs facing down.
- **Adapt:** Use it as a core for cladding in five directions, or stack copies side by side; keep the pinwheel order so each brick locks the next.

## Place it

```json
"assets": ["../../examples/techniques/0230-pinwheel-snot-square/model.mpd"]

{"id": "pinwheel-snot-square", "ref": "0230.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [10, -20, 10]}}
```

Its colours: 72 Dark_Bluish_Grey, 71 Light_Bluish_Grey. Add `"recolour": {"72": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0230.ldr` | result | Four side-studded bricks locked in a square with studs on top and all sides. | `"under": {"stud_at": [10, -20, 10]}`; 16 studs fit a host |

Source: [brick.camp 0230](https://brick.camp/entry/super-snot-square/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0230",
 "title": "Pinwheel square with studs on five faces",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small square core with studs on top and all sides. Four 1 x 2 bricks with studs on several sides lie flat in a pinwheel. Each brick plugs the studs of one end into the underside of the next, so the four lock into a square whose remaining studs all face outward or up.",
 "aliases": ["technique:0230"],
 "families": ["technique", "directions"],
 "subjects": ["studs on all sides", "square core for sideways building", "SNOT cube or slab", "build outward in every direction", "4 x 4 hub with side studs", "base for cladding a square column", "pinwheel lock"],
 "techniques": ["stud tilt 90", "stud tilt 180", "polygon 4", "polygon 4"],
 "key_parts": ["67329"],
 "section": "0230.ldr",
 "model": "examples/techniques/0230-pinwheel-snot-square/model.mpd",
 "model_sha256": "dbfd03537045a86a5647b0dab752be1396e439d1e84b21a38307bc6371498c41",
 "parts_digest": "0a3468427fe78cf2",
 "preview": "examples/techniques/0230-pinwheel-snot-square/image.png",
 "source": "https://brick.camp/entry/super-snot-square/"
}]
```
