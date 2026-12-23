# Stand a plate or tile upright between studs

![Stand a plate or tile upright between studs](image.png)

- **Need:** thin upright panel or ears on top of a plate
- **How it works:** A 1x2 plate or tile is stood on its long edge in the gap between two rows of studs, where friction holds it. Its face or studs then point sideways.
- **Numbers:** Tilted 90 degrees. Gap between studs 8 LDU, equal to plate thickness. Upright part 20 LDU high and 40 LDU long. On the 2x3 plate it is shifted 10 LDU (half a stud) along the row.
- **Key parts:** 3023b 1x2 plate stood vertically, studs facing sideways; 3021 2x3 base plate; 3069b 1x2 tile stood vertically for a smooth wall; 3022 2x2 base plate
- **Mount:** The base underside mounts to the model; the base studs beside the panel and the upright plate's two side studs are free.
- **Adapt:** Use longer plates or tiles and any base with two adjacent stud rows; they can sit at any position along the gap.
- **Care:** Held by friction only; no stud joint.

## Place it

```json
"assets": ["../../examples/techniques/0029-pony-ear/model.mpd"]

{"id": "pony-ear", "ref": "0029 - pony-ear-plate.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, 8, 10]}}
```

Its colours: 25 Orange, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0029 - pony-ear-plate.ldr` | result | 1x2 plate upright between the stud rows of a 2x3 plate. | `"on": {"socket_at": [0, 8, 10]}`; 6 undersides fit a host |
| `0029 - pony-ear-tile.ldr` | variant | 1x2 tile upright between the studs of a 2x2 plate. | `"on": {"socket_at": [50, 8, -10]}`; 4 undersides fit a host |

Source: [brick.camp 0029](https://brick.camp/entry/toples/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0029",
 "title": "Stand a plate or tile upright between studs",
 "kind": "technique",
 "scope": "construction",
 "lesson": "thin upright panel or ears on top of a plate. A 1x2 plate or tile is stood on its long edge in the gap between two rows of studs, where friction holds it. Its face or studs then point sideways.",
 "aliases": ["technique:0029"],
 "families": ["technique", "directions"],
 "subjects": ["vertical plate between studs", "horse ears", "thin upright wall", "small sign or fin", "sideways studs without brackets", "tile standing on edge", "windscreen or divider panel", "half stud thin partition"],
 "techniques": ["stud tilt 90", "stud shift 10"],
 "key_parts": ["3021", "3022", "3023b", "3069b"],
 "section": "0029 - pony-ear-plate.ldr",
 "model": "examples/techniques/0029-pony-ear/model.mpd",
 "model_sha256": "c45513e843c292a668d2c8604b6bd2bfe85e2e015a58d27569fba40ef34ae8f8",
 "parts_digest": "adab98f5872f8712",
 "preview": "examples/techniques/0029-pony-ear/image.png",
 "source": "https://brick.camp/entry/toples/"
}]
```
