# Side plates plugged into Technic holes, shifted half stud

![Side plates plugged into Technic holes, shifted half stud](image.png)

- **Need:** Mount thin plates sideways on a brick face, half a stud over
- **How it works:** Plates are turned on edge and their studs push into the side holes of a Technic brick. The 1x4 brick has its three holes between its top studs, so a 1x3 plate sits half a stud in from each end. The 1x2 brick with two holes holds a 1x2 plate flush with no shift.
- **Numbers:** Plates turned 90 degrees, studs pointing inward from two opposite faces. Shift along the length is 10 LDU on the 1x4 brick and 0 on the 1x2 two-hole brick. Hole centres are 10 LDU below the brick top. Each plate adds 8 LDU of thickness.
- **Key parts:** 3701 1x4 Technic brick: three holes between studs give the half-stud shift; 32000 1x2 Technic brick with two holes: plate lines up with the studs; 3623 1x3 plate on each long face of the 1x4 brick; 3023b 1x2 plate on each long face of the 1x2 brick
- **Mount:** The brick's top studs and underside stay free. The plates show their undersides outward, so parts with studs can be pushed into them sideways.
- **Adapt:** Use a longer 1xN Technic brick with a plate one stud shorter to keep the shift, or leave one face empty.
- **Care:** Plate studs reach into the holes. Only small parts fit this way, because larger ones overlap the surroundings.

## Place it

```json
"assets": ["../../examples/techniques/0150-technic-hole-side-plates/model.mpd"]

{"id": "technic-hole-side-plates", "ref": "0150 - offset-side-plates.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-143, -8, 4]}}
```

Its colours: 47 Trans_Clear, 4 Red. Add `"recolour": {"47": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0150 - offset-side-plates.ldr` | result | 1x4 Technic brick with a 1x3 plate plugged into each long face. | `"on": {"socket_at": [-143, -8, 4]}`; 4 undersides fit a host |
| `0150 - flush-side-plates.ldr` | variant | 1x2 two-hole Technic brick with flush 1x2 plates on both faces. | `"on": {"socket_at": [-206, -8, -60]}`; 2 undersides fit a host |

Source: [brick.camp 0150](https://brick.camp/entry/technic-brick-with-plate-in-holes/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0150",
 "title": "Side plates plugged into Technic holes, shifted half stud",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Mount thin plates sideways on a brick face, half a stud over. Plates are turned on edge and their studs push into the side holes of a Technic brick. The 1x4 brick has its three holes between its top studs, so a 1x3 plate sits half a stud in from each end. The 1x2 brick with two holes holds a 1x2 plate flush with no shift.",
 "aliases": ["technique:0150"],
 "families": ["technique", "directions"],
 "subjects": ["studs in Technic holes", "sideways plates on a brick", "half stud offset sideways", "SNOT on both faces", "side panel for hull or vehicle", "trim on a wall face", "stud into hole"],
 "techniques": ["stud tilt 90", "stud tilt 180", "stud shift 10"],
 "key_parts": ["3023b", "32000", "3623", "3701"],
 "section": "0150 - offset-side-plates.ldr",
 "model": "examples/techniques/0150-technic-hole-side-plates/model.mpd",
 "model_sha256": "f0fb9f6bf79e96ac63adbd2442450fa11455db8c622eea47e0ed3405e5416bf1",
 "parts_digest": "a21fed79d3fb8a58",
 "preview": "examples/techniques/0150-technic-hole-side-plates/image.png",
 "source": "https://brick.camp/entry/technic-brick-with-plate-in-holes/"
}]
```
