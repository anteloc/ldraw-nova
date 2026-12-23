# Reverse studs with a bracket in a Technic brick

![Reverse studs with a bracket in a Technic brick](image.png)

- **Need:** Studs pointing both up and down from one small unit
- **How it works:** A 1x2 down bracket has its two sideways studs pushed into the two holes on the back of a 1x2 Technic brick. Its other flange sticks out behind the brick with studs pointing down.
- **Numbers:** Studs turned 180 degrees. Down studs start level with the brick's bottom face, 24 LDU below the up studs' base, and sit 20 LDU (one stud) behind them. Footprint 2 x 2 studs, 1 brick high.
- **Key parts:** 32000 1x2 Technic brick with holes; gives the up studs and holds the bracket; 99781 1x2 - 1x2 down bracket; its studs go into the holes, its flange gives the down studs
- **Mount:** Two studs on the brick face up, two bracket studs face down one stud behind. The brick's underside is free, and the holes on the front face still take studs or pins.
- **Adapt:** Use a longer Technic brick and repeat brackets along it. The one brick height and one stud set-back stay the same.

## Place it

```json
"assets": ["../../examples/techniques/0174-bracket-stud-inverter/model.mpd"]

{"id": "bracket-stud-inverter", "ref": "0174.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, -49, 28]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0174.ldr` | result | Technic brick with a bracket in its back holes, studs up and down. | `"on": {"socket_at": [-10, -49, 28]}`; 2 undersides fit a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0174](https://brick.camp/entry/bracket-in-technic-brick/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0174",
 "title": "Reverse studs with a bracket in a Technic brick",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Studs pointing both up and down from one small unit. A 1x2 down bracket has its two sideways studs pushed into the two holes on the back of a 1x2 Technic brick. Its other flange sticks out behind the brick with studs pointing down.",
 "aliases": ["technique:0174"],
 "families": ["technique", "directions"],
 "subjects": ["reverse studs", "studs up and down", "stud inverter", "build downward", "upside down plates", "snot underside", "hanging detail under wing", "small inverted studs"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["32000", "99781"],
 "section": "0174.ldr",
 "model": "examples/techniques/0174-bracket-stud-inverter/model.mpd",
 "model_sha256": "782d5803d0a98d650434f61e97299802d79aae35a1213990977d67ffe3e6c4a0",
 "parts_digest": "0dcbe20436ed4c51",
 "preview": "examples/techniques/0174-bracket-stud-inverter/image.png",
 "source": "https://brick.camp/entry/bracket-in-technic-brick/"
}]
```
