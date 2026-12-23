# Hang plates backwards in a Technic plate's holes

![Hang plates backwards in a Technic plate's holes](image.png)

- **Need:** thin double sided strip with studs facing opposite ways
- **How it works:** A 2x4 plate sits centred on the four middle studs of a 1x6 Technic plate, half a stud across. A 1x2 plate at each end faces the other way, with one of its studs pushed into the Technic plate's end hole.
- **Numbers:** End plates tilted 180 degrees. Total 120 x 40 LDU (6 x 2 studs), 16 LDU thick. Cross offset 10 LDU. End holes 50 LDU either side of the centre.
- **Key parts:** 4262 1x6 Technic plate with end holes and middle studs; 3023b 1x2 plates, one stud in each end hole, facing backwards; 3020 2x4 plate on the middle studs, flush with the end plates; 4263 1x4 Technic plate shown as another size; 4442 1x8 size; 2719 1x10 size
- **Mount:** The 2x4 plate's studs face one way; the end plates' second studs face the opposite way, past the sides of the Technic plate.
- **Adapt:** Use a 1x4, 1x8 or 1x10 Technic plate with a matching middle plate; keep one reversed plate at each end hole.
- **Care:** Each end plate is held by a single stud and can turn.

## Place it

```json
"assets": ["../../examples/techniques/0026-technic-plate-snot/model.mpd"]

{"id": "technic-plate-snot", "ref": "0026 - technic-plate-snot.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-100.414, -101.999, -34.999], "socket_axis": "+Z"}}
```

Its colours: 4 Red, 25 Orange, 14 Yellow. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0026 - technic-plate-snot.ldr` | result | 1x6 Technic plate with a 2x4 plate and two reversed 1x2 plates. | `"on": {"socket_at": [-100.414, -101.999, -34.999], "socket_axis": "+Z"}`; 4 undersides fit a host; keep X -10 to 10, Z -70 to 50 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `4263.dat` | variant | Bare 1x4 Technic plate, a shorter base. | a part: `part 4263` lists its studs and undersides |
| `4262.dat` | variant | Bare 1x6 Technic plate, the base used. | a part: `part 4262` lists its studs and undersides |
| `4442.dat` | variant | Bare 1x8 Technic plate, a longer base. | a part: `part 4442` lists its studs and undersides |
| `2719.dat` | variant | Bare 1x10 Technic plate, the longest base. | a part: `part 2719` lists its studs and undersides |

Source: [brick.camp 0026](https://brick.camp/entry/technic-plate-with-plates-in-holes/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0026",
 "title": "Hang plates backwards in a Technic plate's holes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "thin double sided strip with studs facing opposite ways. A 2x4 plate sits centred on the four middle studs of a 1x6 Technic plate, half a stud across. A 1x2 plate at each end faces the other way, with one of its studs pushed into the Technic plate's end hole.",
 "aliases": ["technique:0026"],
 "families": ["technique", "directions"],
 "subjects": ["studs on both sides strip", "technic plate hole stud", "reverse facing plate", "half stud offset plate", "thin wing or fin", "flat beam with backward studs", "plate in technic hole", "slim double sided bar"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["2719", "3020", "3023b", "4262", "4263", "4442"],
 "section": "0026 - technic-plate-snot.ldr",
 "model": "examples/techniques/0026-technic-plate-snot/model.mpd",
 "model_sha256": "08c40a5ef26c5e219c6591e6df423243d95eefb67108ad2b8f61ca361f1b9ac5",
 "parts_digest": "9e71040c5b076eea",
 "preview": "examples/techniques/0026-technic-plate-snot/image.png",
 "source": "https://brick.camp/entry/technic-plate-with-plates-in-holes/"
}]
```
