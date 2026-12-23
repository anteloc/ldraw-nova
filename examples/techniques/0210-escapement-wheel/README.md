# Twelve-tooth escapement wheel from four Technic rotors

![Twelve-tooth escapement wheel from four Technic rotors](image.png)

- **Need:** clock escapement wheel with twelve evenly spaced slanting teeth
- **How it works:** Four three-blade rotors share one axle, in two levels and turned so their arms fall every 30 degrees. A half pin holds a toothed toggle joint on each arm, and a notched 2L axle in its end carries a half-width liftarm set across the arm as a tooth.
- **Numbers:** 12 teeth at 30 degree pitch. Radius to pins 40 LDU, to toggle joint origin 60 LDU, to liftarm axle hole 80 LDU. Two levels 20 LDU apart. About 11 studs across and 4 studs deep.
- **Key parts:** 2712 three-blade rotor, four stacked to give twelve arms; 4274 half pin joining a toggle joint to a rotor arm; 4273b toothed toggle joint that extends each arm; 32062 notched axle joining toggle joint to tooth; 2825 half-width liftarm used as a slanting tooth; 3705 4L axle through the centre
- **Mount:** Turns on the centre axle; put the axle through holes in a frame and drive it from there. The wheel stands in any plane.
- **Adapt:** Use fewer rotors for fewer teeth, keeping them evenly turned. All liftarms must point the same way round, and alternate levels keep them clear of each other.
- **Care:** A pendulum and pallet are needed for a working clock and are not included.

## Place it

```json
"assets": ["../../examples/techniques/0210-escapement-wheel/model.mpd"]

{"id": "escapement-wheel", "ref": "0210.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-35, -40, 5]}}
```

Its colours: 7 Light_Grey, 0 Black, 1 Blue, 4 Red. Add `"recolour": {"7": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0210.ldr` | result | Finished twelve-tooth wheel on its centre axle. | `"under": {"stud_at": [-35, -40, 5]}`; 1 stud fits a host; other parts reach 21.5 LDU past it, so join through 4 stacked 1 x 1 round plates (85861) |
| `0210 - rotor.ldr` | segment | One three-arm rotor with its joints and axles; used four times. | `"under": {"stud_at": [0, -8, -10]}`; 1 stud fits a host; other parts reach 6 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |

Source: [brick.camp 0210](https://brick.camp/entry/technic-escapement-wheel-v2/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0210",
 "title": "Twelve-tooth escapement wheel from four Technic rotors",
 "kind": "technique",
 "scope": "construction",
 "lesson": "clock escapement wheel with twelve evenly spaced slanting teeth. Four three-blade rotors share one axle, in two levels and turned so their arms fall every 30 degrees. A half pin holds a toothed toggle joint on each arm, and a notched 2L axle in its end carries a half-width liftarm set across the arm as a tooth.",
 "aliases": ["technique:0210"],
 "families": ["technique", "mechanisms"],
 "subjects": ["clock wheel", "escape wheel", "pendulum clock mechanism", "spiked star wheel", "twelve sided wheel", "ratchet wheel", "sawblade shape"],
 "techniques": ["polygon 12", "star 12"],
 "key_parts": ["2712", "2825", "32062", "3705", "4273b", "4274"],
 "section": "0210.ldr",
 "model": "examples/techniques/0210-escapement-wheel/model.mpd",
 "model_sha256": "f7b69109834b2d4e810f8ddb965e4e814ced61cd692a9e69aecd49fcc356dd71",
 "parts_digest": "208eeb99cdd0a9cb",
 "preview": "examples/techniques/0210-escapement-wheel/image.png",
 "source": "https://brick.camp/entry/technic-escapement-wheel-v2/"
}]
```
