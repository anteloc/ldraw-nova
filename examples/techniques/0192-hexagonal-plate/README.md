# Hexagonal plate with stud pads at 120 degrees

![Hexagonal plate with stud pads at 120 degrees](image.png)

- **Need:** a base that points studs in three directions 60 degrees apart
- **How it works:** A single moulded hexagonal plate carries three 2 x 2 stud pads set 120 degrees apart around a central pin hole. Its three long edges each have a bar and ridges, so parts can clip on between the pads.
- **Numbers:** Three pads at 120 degrees, so edges at 60 degrees to each other; pad centres 40 LDU from the hole; fits about a 6 x 6 stud footprint; one part.
- **Key parts:** 27255 hexagonal 6 x 6 plate with pin hole, three stud pads and three edge handles
- **Mount:** Studs up: three 2 x 2 pads are free, the central hole takes a pin, the edge bars take clips and the underside can take studs.
- **Adapt:** Use the pads to start walls or arms at 120 degrees, or join several plates by their edges. Keep parts on one pad independent of the other pads' grids.
- **Care:** The three pads are not on one common stud grid.

## Place it

```json
"assets": ["../../examples/techniques/0192-hexagonal-plate/model.mpd"]

{"id": "hexagonal-plate", "ref": "0192.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 7 Light_Grey. Add `"recolour": {"7": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0192.ldr` | result | The single hexagonal plate seen from above. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0192](https://brick.camp/entry/plate-6x6-hexagonal/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0192",
 "title": "Hexagonal plate with stud pads at 120 degrees",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a base that points studs in three directions 60 degrees apart. A single moulded hexagonal plate carries three 2 x 2 stud pads set 120 degrees apart around a central pin hole. Its three long edges each have a bar and ridges, so parts can clip on between the pads.",
 "aliases": ["technique:0192"],
 "families": ["technique", "angles"],
 "subjects": ["hexagon plate", "triangular base", "60 degree angle", "three way hub", "120 degree arms", "shield shape", "snowflake or propeller centre"],
 "techniques": ["stud turn 60"],
 "key_parts": ["27255"],
 "section": "0192.ldr",
 "model": "examples/techniques/0192-hexagonal-plate/model.mpd",
 "model_sha256": "899d7acd98e63aedab42baa3511c4ece028874bd5551597f7ebbcc91f6d40b05",
 "parts_digest": "e7c7bc8a099885d4",
 "preview": "examples/techniques/0192-hexagonal-plate/image.png",
 "source": "https://brick.camp/entry/plate-6x6-hexagonal/"
}]
```
