# Two ball plates tilted 30 degrees in a hinge base

![Two ball plates tilted 30 degrees in a hinge base](image.png)

- **Need:** tilt two small plates at an angle on a shared axis
- **How it works:** The balls of two plates with a side ball go into the two ends of a 1 x 2 hinge base. Both plates can swing about that line and are shown leaning 30 degrees.
- **Numbers:** Tilt 30 degrees as shown; plate origins 60 LDU apart, about 7.6 LDU below the hinge base origin; about 4 x 2 studs, one brick tall.
- **Key parts:** 3937 hinge base that receives a ball at each end; 14417 plate with side ball that becomes a tilting wing
- **Mount:** The hinge base's underside mounts on studs; each side plate keeps its studs and underside free for slopes, panels or lamps.
- **Adapt:** Set each plate to its own angle, or build across both to make one tilting panel, keeping the 60 LDU spacing.
- **Care:** Balls in a hinge base are not a standard connection; the builder reports it has held for years.

## Place it

```json
"assets": ["../../examples/techniques/0221-towballs-in-hinge-base/model.mpd"]

{"id": "towballs-in-hinge-base", "ref": "0221.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 72 Dark_Bluish_Grey, 14 Yellow. Add `"recolour": {"72": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0221.ldr` | result | Hinge base holding a tilted ball plate on each side. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0221](https://brick.camp/entry/towballs-in-hinge-base/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0221",
 "title": "Two ball plates tilted 30 degrees in a hinge base",
 "kind": "technique",
 "scope": "construction",
 "lesson": "tilt two small plates at an angle on a shared axis. The balls of two plates with a side ball go into the two ends of a 1 x 2 hinge base. Both plates can swing about that line and are shown leaning 30 degrees.",
 "aliases": ["technique:0221"],
 "families": ["technique", "angles"],
 "subjects": ["adjustable angle panel", "tilted wings", "30 degree roof or spoiler", "swinging side plates", "solar panel tilt", "car mirror or fin", "ball joint hinge brick trick", "angled side details"],
 "techniques": ["stud tilt 30"],
 "key_parts": ["14417", "3937"],
 "section": "0221.ldr",
 "model": "examples/techniques/0221-towballs-in-hinge-base/model.mpd",
 "model_sha256": "e4fbb114e79b62db8576e6a54bf00dff21faf65979a9af1638d3f280de4f5d3a",
 "parts_digest": "d722bbee5e7b6615",
 "preview": "examples/techniques/0221-towballs-in-hinge-base/image.png",
 "source": "https://brick.camp/entry/towballs-in-hinge-base/"
}]
```
