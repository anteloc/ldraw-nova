# Studs facing four ways between two boat studs

![Studs facing four ways between two boat studs](image.png)

- **Need:** I want a small core with fins or studs facing all four sides
- **How it works:** Two 2x2 dishes face each other, one upside down, each turned 45 degrees. The handle bar of each upright 1x2 plate (2540) has its ends seated in the underside sockets of both dishes, giving four plates in a pinwheel.
- **Numbers:** Plates face +X, -X, +Z and -Z. Dishes turned 45 deg; dish origins 40 LDU apart vertically. Each plate origin is 34 LDU from the axis along its side and 2 LDU off it sideways, so fin tips reach 44 LDU. Listed size 4 x 4 studs x 7 plates.
- **Key parts:** 2540 upright 1x2 plate with handle; its bar is the post; 2654a 2x2 dish (boat stud); underside sockets hold the bar ends
- **Mount:** Attach other parts to the studs on the four upright plates. The dishes give rounded top and bottom faces with no free studs.
- **Adapt:** One to four plates can be fitted. The dish spacing of 40 LDU is set by the 1x2 handle length.
- **Care:** The plates hang on bar joints only; the checks do not recognise a bar end in a dish as a joint.

## Place it

```json
"assets": ["../../examples/techniques/0003-boat-stud-handle-core/model.mpd"]

{"id": "boat-stud-handle-core", "ref": "0003 - four-way-core.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0003 - four-way-core.ldr` | result | Four handle plates held between a lower and an upper dish. | see Mount: no free stud or underside that a host can reach |
| `0003 - half-built-core.ldr` | aid | Lower dish with two handle plates, showing how the bars seat. | – |

Source: [brick.camp 0003](https://brick.camp/entry/boat-studs-with-plate-1x2-handles/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0003",
 "title": "Studs facing four ways between two boat studs",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I want a small core with fins or studs facing all four sides. Two 2x2 dishes face each other, one upside down, each turned 45 degrees. The handle bar of each upright 1x2 plate (2540) has its ends seated in the underside sockets of both dishes, giving four plates in a pinwheel.",
 "aliases": ["technique:0003"],
 "families": ["technique", "directions"],
 "subjects": ["studs on four sides", "pinwheel fins", "small round core with fins", "rotor or turbine hub", "lantern shape", "plates facing four directions", "rocket thruster detail", "bars held in dish underside"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["2540", "2654a"],
 "section": "0003 - four-way-core.ldr",
 "model": "examples/techniques/0003-boat-stud-handle-core/model.mpd",
 "model_sha256": "62fee554d8d3bff5b8cad578a0bbd6d74070c1858723f5ef2039a297c64138e3",
 "parts_digest": "8227cf25eb51bd5f",
 "preview": "examples/techniques/0003-boat-stud-handle-core/image.png",
 "source": "https://brick.camp/entry/boat-studs-with-plate-1x2-handles/"
}]
```
