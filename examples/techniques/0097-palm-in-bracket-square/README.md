# Palm top seated in a square of brackets

![Palm top seated in a square of brackets](image.png)

- **Need:** a one-point core with studs on four sides and a top post
- **How it works:** Four 1 x 2 - 2 x 2 down brackets are stud-locked into a square with their faces outward on four sides. A palm tree top is placed in the middle, turned over so that its arms reach down into the square and its post sticks up.
- **Numbers:** 4 brackets at 90 degree steps, each about 26 LDU from the centre; 3 x 3 studs footprint, about 4 studs (80 LDU) high; palm top flipped 180 degrees.
- **Key parts:** 44728 bracket, one side of the square with studs facing out; 2566 palm top used upside down as a centre insert with a post
- **Mount:** The four outer faces carry studs or hollow studs for sideways building. The palm top's round post points up and can take a clip or a hollow part.
- **Adapt:** The bracket square works alone as a four-sided studs core; put other inserts in the middle. Keep the brackets turned 90 degrees from each other.
- **Care:** The palm top has no recorded joint and only touches the brackets. Part 2566 is marked obsolete.

## Place it

```json
"assets": ["../../examples/techniques/0097-palm-in-bracket-square/model.mpd"]

{"id": "palm-in-bracket-square", "ref": "0097.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [0, 38.649, 7.52], "stud_axis": "+X"}}
```

Its colours: 25 Orange, 14 Yellow, 70 Reddish_Brown. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0097.ldr` | result | four brackets in a square with the palm top standing in the middle | `"under": {"stud_at": [0, 38.649, 7.52], "stud_axis": "+X"}`; 2 studs fit a host |

Source: [brick.camp 0097](https://brick.camp/entry/palm-top-in-bracket-square/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0097",
 "title": "Palm top seated in a square of brackets",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a one-point core with studs on four sides and a top post. Four 1 x 2 - 2 x 2 down brackets are stud-locked into a square with their faces outward on four sides. A palm tree top is placed in the middle, turned over so that its arms reach down into the square and its post sticks up.",
 "aliases": ["technique:0097"],
 "families": ["technique", "directions"],
 "subjects": ["studs on all four sides", "square core sideways building", "lantern or post top", "mast with side studs", "hold a part inside brackets", "small turret core", "3x3 snot block"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["2566", "44728"],
 "section": "0097.ldr",
 "model": "examples/techniques/0097-palm-in-bracket-square/model.mpd",
 "model_sha256": "66cda8e44f61ac32370c0ab5d778dab38578c9daf7387588230294d8fff55071",
 "parts_digest": "46fbf0d1e22613d7",
 "preview": "examples/techniques/0097-palm-in-bracket-square/image.png",
 "source": "https://brick.camp/entry/palm-top-in-bracket-square/"
}]
```
