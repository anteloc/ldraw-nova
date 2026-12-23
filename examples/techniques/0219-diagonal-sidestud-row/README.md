# Diagonal 45 degree brick row across a 3 x 3 plate

![Diagonal 45 degree brick row across a 3 x 3 plate](image.png)

- **Need:** mount a brick at 45 degrees with almost no stress
- **How it works:** A row of end brick, side-stud brick, plate and end brick is stacked sideways and laid corner to corner on a 3 x 3 plate. A half pin with a stud goes through each end brick into the plate's underside at two opposite corners, which holds the row at 45 degrees.
- **Numbers:** Turned 45 degrees; row 76 LDU long (24 + 20 + 8 + 24); pin holes 56 LDU apart against 56.57 for the plate's corner diagonal, so only about 0.6 LDU off.
- **Key parts:** 47905 middle brick whose opposite studs join the two halves of the row and whose top stud points sideways at 45 degrees; 6541 end bricks with a hole for the pin; 89678 half pin with stud that fixes each end to the plate; 3024 8 LDU spacer that brings the pin spacing to the diagonal; 11212 3 x 3 base plate whose underside takes the two pin studs
- **Mount:** The 3 x 3 plate's studs face away from the row and are free. The middle brick's top stud and underside point at 45 degrees, and a stud sits at each end of the row along the diagonal.
- **Adapt:** Build on the middle brick's stud or the end studs; for another diagonal, keep the pin spacing within a fraction of an LDU of the stud-to-stud diagonal.
- **Care:** Pin spacing is about 0.57 LDU short of the true diagonal, a very small stress.

## Place it

```json
"assets": ["../../examples/techniques/0219-diagonal-sidestud-row/model.mpd"]

{"id": "diagonal-sidestud-row", "ref": "0219.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-12.571, 0, -2.02], "stud_axis": "-X"}}
```

Its colours: 4 Red, 14 Yellow, 19 Tan, 15 White. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0219.ldr` | result | A 45 degree row of small bricks pinned across the underside of a 3 x 3 plate. | `"under": {"stud_at": [-12.571, 0, -2.02], "stud_axis": "-X"}`; 9 studs fit a host |

Source: [brick.camp 0219](https://brick.camp/entry/brick-1x1-sidestuds-angled-45deg/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0219",
 "title": "Diagonal 45 degree brick row across a 3 x 3 plate",
 "kind": "technique",
 "scope": "construction",
 "lesson": "mount a brick at 45 degrees with almost no stress. A row of end brick, side-stud brick, plate and end brick is stacked sideways and laid corner to corner on a 3 x 3 plate. A half pin with a stud goes through each end brick into the plate's underside at two opposite corners, which holds the row at 45 degrees.",
 "aliases": ["technique:0219"],
 "families": ["technique", "angles"],
 "subjects": ["45 degree angle brick", "diagonal detail on wall", "rotated stud sideways", "diamond oriented brick", "angled gun or strut", "diagonal across 3x3", "turn a brick 45 degrees", "half pin angle trick"],
 "techniques": ["stud tilt 90", "stud turn 45"],
 "key_parts": ["11212", "3024", "47905", "6541", "89678"],
 "section": "0219.ldr",
 "model": "examples/techniques/0219-diagonal-sidestud-row/model.mpd",
 "model_sha256": "55d48d42384896e96bdd0c811001a669a4980e53e93e202d6d94798b17974fe8",
 "parts_digest": "3c4a044413c6d4da",
 "preview": "examples/techniques/0219-diagonal-sidestud-row/image.png",
 "source": "https://brick.camp/entry/brick-1x1-sidestuds-angled-45deg/"
}]
```
