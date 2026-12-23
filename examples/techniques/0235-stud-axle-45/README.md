# Hold an axle at 45 degrees between studs

![Hold an axle at 45 degrees between studs](image.png)

- **Need:** An axle turned exactly 45 degrees against a studded plate
- **How it works:** An offset axle joiner sits between four studs of a Technic plate, its notches clearing them, turned so its axle comes out 45 degrees from the usual cross. The axle passes through the plate hole behind it.
- **Numbers:** 45 degree axle turn; joiners 20 LDU apart, one per plate hole; plate 2 x 4 studs, 80 by 40 LDU; about 80 LDU deep overall; joiners 2 studs long, axles 3 studs long.
- **Key parts:** 6538b Offset axle joiner whose notches fit between studs with the axle turned 45 degrees; 3709b Technic plate 2 x 4 whose holes take the axles and whose studs hold the joiners; 4519 Axles through the plate holes into the joiners
- **Mount:** The plate stands upright with studs toward the joiners; its back face is free apart from the axle ends, which stick out 32 LDU. Joiner front ends take further axles.
- **Adapt:** Place joiners in any hole of a longer Technic plate, mixing turned and plain ones. Holes are 20 LDU apart.
- **Care:** Use the offset joiner version for the turn; the plain versions give no 45 degree offset.

## Place it

```json
"assets": ["../../examples/techniques/0235-stud-axle-45/model.mpd"]

{"id": "stud-axle-45", "ref": "0235 - turned-axle-joiner.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 1 Blue, 0 Black. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0235 - turned-axle-joiner.ldr` | result | Yellow notched joiner between studs on the Technic plate, its axle turned 45 degrees. | see Mount: no free stud or underside that a host can reach |
| `0235 - plain-joiner-with-ridges.ldr` | variant | Grey ridged joiner and axle in the normal plus position, for comparison. | see Mount: no free stud or underside that a host can reach |
| `0235 - smooth-joiner.ldr` | variant | Red smooth joiner and axle in the normal plus position, for comparison. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0235](https://brick.camp/entry/6538b-axle-connector-angle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0235",
 "title": "Hold an axle at 45 degrees between studs",
 "kind": "technique",
 "scope": "construction",
 "lesson": "An axle turned exactly 45 degrees against a studded plate. An offset axle joiner sits between four studs of a Technic plate, its notches clearing them, turned so its axle comes out 45 degrees from the usual cross. The axle passes through the plate hole behind it.",
 "aliases": ["technique:0235"],
 "families": ["technique", "angles"],
 "subjects": ["axle at 45 degrees", "rotate axle between studs", "diagonal Technic cross", "half turned axle mount", "angled lever or antenna from plate", "axle joiner between studs", "exact 45 degree twist"],
 "techniques": ["axle turn 45"],
 "key_parts": ["3709b", "4519", "6538b"],
 "section": "0235 - turned-axle-joiner.ldr",
 "model": "examples/techniques/0235-stud-axle-45/model.mpd",
 "model_sha256": "93916edc91d4c1194d4ee805a85cc2ef717dc8fd667118c4e2fdb2be9aae9dae",
 "parts_digest": "0fbfe78160151b38",
 "preview": "examples/techniques/0235-stud-axle-45/image.png",
 "source": "https://brick.camp/entry/6538b-axle-connector-angle/"
}]
```
