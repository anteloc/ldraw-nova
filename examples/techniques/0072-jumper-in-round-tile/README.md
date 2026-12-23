# Jumper stud in round tile hole joins plates face to face

![Jumper stud in round tile hole joins plates face to face](image.png)

- **Need:** reverse stud direction in two plates with free rotation
- **How it works:** A 2 x 2 jumper plate is turned over and its centre stud goes into the hole of a 2 x 2 round tile. The two top faces meet, so both undersides point outward in opposite directions.
- **Numbers:** Studs turned 180 degrees; 2 x 2 footprint; 16 LDU (2 plates) total; single central connection, any rotation angle.
- **Key parts:** 15535 round tile with a centre hole that takes a stud; 87580 jumper plate whose single centre stud plugs into the hole
- **Mount:** The tile's underside sits on studs pointing up; the jumper's underside faces up and takes parts built upside down.
- **Adapt:** Turn one half to any angle about the centre stud; both halves stay centred on the same axis.
- **Care:** One stud only, so it can rotate unless braced.

## Place it

```json
"assets": ["../../examples/techniques/0072-jumper-in-round-tile/model.mpd"]

{"id": "jumper-in-round-tile", "ref": "0072 - jumper-in-round-tile.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 8, -10]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0072 - jumper-in-round-tile.ldr` | result | Inverted jumper plugged into the round tile from above. | `"on": {"socket_at": [-10, 8, -10]}`; 4 undersides fit a host |
| `15535.dat` | aid | The round tile with hole shown alone. | a part: `part 15535` lists its studs and undersides |
| `87580.dat` | aid | The jumper plate shown alone, stud up. | a part: `part 87580` lists its studs and undersides |

Source: [brick.camp 0072](https://brick.camp/entry/jumper-in-donut-tile/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0072",
 "title": "Jumper stud in round tile hole joins plates face to face",
 "kind": "technique",
 "scope": "construction",
 "lesson": "reverse stud direction in two plates with free rotation. A 2 x 2 jumper plate is turned over and its centre stud goes into the hole of a 2 x 2 round tile. The two top faces meet, so both undersides point outward in opposite directions.",
 "aliases": ["technique:0072"],
 "families": ["technique", "directions"],
 "subjects": ["upside down building two plates", "rotate a section to any angle", "180 degree stud reversal", "thin turntable", "swivel plate", "round base under square top", "centred rotating detail", "inverted mount"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["15535", "87580"],
 "section": "0072 - jumper-in-round-tile.ldr",
 "model": "examples/techniques/0072-jumper-in-round-tile/model.mpd",
 "model_sha256": "cb91a82c7cbcfdd7a4638522ecac17689a0605368aa7bf6703f51586d2b0f1ea",
 "parts_digest": "067000d3cd656289",
 "preview": "examples/techniques/0072-jumper-in-round-tile/image.png",
 "source": "https://brick.camp/entry/jumper-in-donut-tile/"
}]
```
