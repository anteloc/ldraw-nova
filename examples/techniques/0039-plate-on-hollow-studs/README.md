# Plate underside pegs sit in Technic brick hollow studs

![Plate underside pegs sit in Technic brick hollow studs](image.png)

- **Need:** centre a 1 x 3 plate on a 1 x 2 brick
- **How it works:** The two small pegs under a 1 x 3 plate fit inside the two hollow studs of a 1 x 2 Technic brick. The peg spacing matches the stud spacing, so the plate sits centred, half a stud off the usual grid.
- **Numbers:** Shift 10 LDU along the row; the 60 LDU plate overhangs the 40 LDU brick by 10 at each end; height 32 LDU (brick plus plate).
- **Key parts:** 3623 1 x 3 plate whose underside pegs enter the studs; 3700 1 x 2 Technic brick with hollow studs
- **Mount:** The brick's underside goes on the model's studs and the plate offers three studs half a stud off their grid. Studs are up.
- **Adapt:** Other 1 x N plates work on any hollow studs, giving a half-stud shift; keep the pegs over hollow studs, spaced 20 LDU.
- **Care:** Needs hollow studs; solid studs will not take the pegs.

## Place it

```json
"assets": ["../../examples/techniques/0039-plate-on-hollow-studs/model.mpd"]

{"id": "plate-on-hollow-studs", "ref": "0039 - plate-on-hollow-studs.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [40, 24, 60]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0039 - plate-on-hollow-studs.ldr` | result | 1 x 3 plate centred on a 1 x 2 Technic brick. | `"on": {"socket_at": [40, 24, 60]}`; 2 undersides fit a host |
| `0039 - plate-on-hollow-studs-exploded.ldr` | exploded view | Plate tipped up above the brick to show its underside pegs. | – |

Source: [brick.camp 0039](https://brick.camp/entry/plate-on-hollow-studs/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0039",
 "title": "Plate underside pegs sit in Technic brick hollow studs",
 "kind": "technique",
 "scope": "construction",
 "lesson": "centre a 1 x 3 plate on a 1 x 2 brick. The two small pegs under a 1 x 3 plate fit inside the two hollow studs of a 1 x 2 Technic brick. The peg spacing matches the stud spacing, so the plate sits centred, half a stud off the usual grid.",
 "aliases": ["technique:0039"],
 "families": ["technique", "offsets"],
 "subjects": ["half stud offset", "centre 3 long plate on 2 long brick", "overhang half a stud each side", "jumper without jumper plate", "symmetrical ledge or lintel", "off grid plate", "hollow stud trick"],
 "techniques": ["stud shift 10"],
 "key_parts": ["3623", "3700"],
 "section": "0039 - plate-on-hollow-studs.ldr",
 "model": "examples/techniques/0039-plate-on-hollow-studs/model.mpd",
 "model_sha256": "4b7cacf339b88d87ec468e0b9ca43df8b824ac021171bf45442a3b7dabcb1a69",
 "parts_digest": "8f2e5fc7cddd0beb",
 "preview": "examples/techniques/0039-plate-on-hollow-studs/image.png",
 "source": "https://brick.camp/entry/plate-on-hollow-studs/"
}]
```
