# Box with studs outward on all six sides

![Box with studs outward on all six sides](image.png)

- **Need:** a square column or box with studs facing every direction
- **How it works:** Near each end four small bricks with studs all round stand in a pinwheel, pinned together by lipstick pieces pushed through their hollow side studs. Four upright lipsticks join the two cores through the end rings of the bricks. Inverted slopes on the side studs form the walls, edges and end faces.
- **Numbers:** Full box about 88 x 88 LDU and 168 LDU (21 plates) high between faces, studs extra; 60 parts; two identical end cores 80 LDU apart. Studs tilted 90 and 180 degrees.
- **Key parts:** 4595 small brick with studs all round, four per core; 3676 inverted double convex slope closing the ends and corners; 3660a inverted 2 x 2 slope forming the middle of the walls; 25866p01 lipstick used as a pin through hollow studs
- **Mount:** Every face carries studs, so plates or tiles can be added on all six sides.
- **Adapt:** Recolour the middle slopes for bands. Keep each core of four side-stud bricks; the wall slopes set the spacing between the two cores.
- **Care:** The checks do not recognise a lipstick in a hollow stud as a joint.

## Place it

```json
"assets": ["../../examples/techniques/0204-slope-box-six-sided/model.mpd"]

{"id": "slope-box-six-sided", "ref": "0204 - box.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-130, -58, -120]}}
```

Its colours: 72 Dark_Bluish_Grey, 25 Orange, 5 Dark_Pink, 0 Black. Add `"recolour": {"72": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0204 - box.ldr` | result | Closed tall box, studs outward on every face. | `"under": {"stud_at": [-130, -58, -120]}`; 16 studs fit a host |
| `0204 - cutaway.ldr` | other view | Same box with two walls left off to show the cores and rods. | – |

Source: [brick.camp 0204](https://brick.camp/entry/slope-inv-camera-lipstick-box/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0204",
 "title": "Box with studs outward on all six sides",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a square column or box with studs facing every direction. Near each end four small bricks with studs all round stand in a pinwheel, pinned together by lipstick pieces pushed through their hollow side studs. Four upright lipsticks join the two cores through the end rings of the bricks. Inverted slopes on the side studs form the walls, edges and end faces.",
 "aliases": ["technique:0204"],
 "families": ["technique", "solids"],
 "subjects": ["studs on all sides", "six sided box", "square tower core", "pillar with studs everywhere", "SNOT cube", "lamp post or obelisk body", "building block with sideways studs", "sci-fi container"],
 "techniques": ["stud tilt 90", "stud tilt 180", "polyhedron 6"],
 "key_parts": ["25866p01", "3660a", "3676", "4595"],
 "section": "0204 - box.ldr",
 "model": "examples/techniques/0204-slope-box-six-sided/model.mpd",
 "model_sha256": "a09d04c7ff1df323a75502a330e39c933a91aa24d97c228b6d2a4a310659fef3",
 "parts_digest": "79e09207d689f63b",
 "preview": "examples/techniques/0204-slope-box-six-sided/image.png",
 "source": "https://brick.camp/entry/slope-inv-camera-lipstick-box/"
}]
```
