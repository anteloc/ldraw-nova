# Square frame of inverted slopes with side studs

![Square frame of inverted slopes with side studs](image.png)

- **Need:** square block with three studs on each of four sides
- **How it works:** A 1 x 1 brick with studs on four sides holds one inverted double 45 degree slope on each side stud. The slopes lie flat with studs outward, and their slanted ends meet as mitres to close the square.
- **Numbers:** 68 x 68 LDU with a 4 LDU notch at each corner, slopes 20 LDU high, centre brick 24 LDU. 3 studs per side, 12 outward. 5 parts.
- **Key parts:** 4733 centre hub with a stud on each side; 18759 3 wide inverted double slope forming one mitred side
- **Mount:** The centre brick keeps its top stud and bottom socket, so it stacks on the middle position; all four sides offer studs for sideways plates.
- **Adapt:** Recolour the sides or stack frames on the centre brick. The 34 LDU distance from centre to each stud face stays.
- **Care:** Side faces sit 34 LDU from the centre, off the stud grid, and the centre brick reaches 4 LDU below the slopes.

## Place it

```json
"assets": ["../../examples/techniques/0161-slope-square-hub/model.mpd"]

{"id": "slope-square-hub", "ref": "0161.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, 24, 0]}}
```

Its colours: 14 Yellow, 25 Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0161.ldr` | result | Mitred square of four inverted slopes around a brick with four side studs. | `"on": {"socket_at": [0, 24, 0]}`; 1 underside fits a host |

Source: [brick.camp 0161](https://brick.camp/entry/slope-brick-45-3x1-inv-double-square/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0161",
 "title": "Square frame of inverted slopes with side studs",
 "kind": "technique",
 "scope": "construction",
 "lesson": "square block with three studs on each of four sides. A 1 x 1 brick with studs on four sides holds one inverted double 45 degree slope on each side stud. The slopes lie flat with studs outward, and their slanted ends meet as mitres to close the square.",
 "aliases": ["technique:0161"],
 "families": ["technique", "directions"],
 "subjects": ["studs on four sides square", "mitred square frame", "45 degree corner", "tower core with side studs", "square collar", "lantern base", "snot hub", "pedestal with bevelled underside"],
 "techniques": ["stud tilt 90", "stud tilt 180", "polygon 4"],
 "key_parts": ["18759", "4733"],
 "section": "0161.ldr",
 "model": "examples/techniques/0161-slope-square-hub/model.mpd",
 "model_sha256": "5ef3dfb54289cf90daa10b800203c941c2bedcc192b8f401312daa0ca23513ec",
 "parts_digest": "96b61d9f08f4fd68",
 "preview": "examples/techniques/0161-slope-square-hub/image.png",
 "source": "https://brick.camp/entry/slope-brick-45-3x1-inv-double-square/"
}]
```
