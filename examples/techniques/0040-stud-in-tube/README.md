# Studs of a plate fit inside underside tubes

![Studs of a plate fit inside underside tubes](image.png)

- **Need:** centre a 1 wide plate under or over a 2 wide plate
- **How it works:** The studs of a 1 x 3 plate press into the three round tubes under a 2 x 4 plate, instead of gripping between tubes. The tubes run along the centre line, so the narrow plate sits half a stud off the usual grid.
- **Numbers:** Shift 10 LDU across and along; 1 x 3 plate centred on the 2 x 4, ending 10 LDU short at each end; two plates, 16 LDU body height.
- **Key parts:** 3623 1 x 3 plate whose studs enter the tubes; 3020 2 x 4 plate with three underside tubes
- **Mount:** Shown upside down: the 2 x 4 has its studs pointing down and the 1 x 3 shows its underside, with two pegs, facing up. Join by the 2 x 4's studs.
- **Adapt:** Any 1 x N plate can use up to as many tubes as the wider plate has; keep studs on the tube spacing of 20 LDU.
- **Care:** No joint is detected between the plates in the file.

## Place it

```json
"assets": ["../../examples/techniques/0040-stud-in-tube/model.mpd"]

{"id": "stud-in-tube", "ref": "0040 - stud-in-tube.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [1.657, -16, 0], "socket_axis": "-Y"}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0040 - stud-in-tube.ldr` | result | 1 x 3 plate seated by its studs in the tubes of a 2 x 4 plate. | `"on": {"socket_at": [1.657, -16, 0], "socket_axis": "-Y"}`; 3 undersides fit a host |
| `0040 - stud-in-tube-exploded.ldr` | exploded view | The two plates pulled apart to show tubes and studs. | – |

Source: [brick.camp 0040](https://brick.camp/entry/plate-stud-in-tube/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0040",
 "title": "Studs of a plate fit inside underside tubes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "centre a 1 wide plate under or over a 2 wide plate. The studs of a 1 x 3 plate press into the three round tubes under a 2 x 4 plate, instead of gripping between tubes. The tubes run along the centre line, so the narrow plate sits half a stud off the usual grid.",
 "aliases": ["technique:0040"],
 "families": ["technique", "offsets"],
 "subjects": ["half stud offset", "stud into underside tube", "centre narrow plate under wide plate", "off grid underside mounting", "centre line keel under plate", "jumper without jumper plate", "upside down half stud shift"],
 "techniques": ["stud shift 10"],
 "key_parts": ["3020", "3623"],
 "section": "0040 - stud-in-tube.ldr",
 "model": "examples/techniques/0040-stud-in-tube/model.mpd",
 "model_sha256": "4757fb73ac56e20252ef403034ab7b492ac716c4ef6749403ad2c92f3709cc7b",
 "parts_digest": "5a68f86fd7a34cd5",
 "preview": "examples/techniques/0040-stud-in-tube/image.png",
 "source": "https://brick.camp/entry/plate-stud-in-tube/"
}]
```
