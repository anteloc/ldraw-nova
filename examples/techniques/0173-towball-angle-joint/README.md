# Bend two plate stacks 30 degrees on towball joints

![Bend two plate stacks 30 degrees on towball joints](image.png)

- **Need:** A seamless shallow angle between two plate surfaces, for curves
- **How it works:** Each module stacks a socket plate, a towball plate, a 2x2 plate and a 2x4 plate. The two 2x2 stacks sit 2 studs apart along the bend line, so each module's ball snaps into the other's socket. Two ball joints on one line act as a hinge, and the 2x4 faces meet along their edges.
- **Numbers:** 30 degrees between the two faces (15 degrees each side). Module 4 plates high (32 LDU), outer plate 2x4 (40 x 80 LDU). Ball joints 40 LDU apart along the bend line.
- **Key parts:** 63082 2x2 socket plate, bottom layer, receives the partner's ball; 3731 2x2 towball plate, ball reaches into the partner's socket; 3022 2x2 spacer plate; 3020 2x4 outer face, overhangs its 2x2 stack by 2 studs
- **Mount:** The outer 2x4 studs are free on both faces for tiles or plates. Attach each module to a structure through its studs; the bottom socket plate has a free underside.
- **Adapt:** A pair of modules makes one bend; a longer curve needs further ball and socket layers on each face. Keep the two stacks offset by 2 studs along the bend line.
- **Care:** The ball joints can turn, so 30 degrees is the angle shown, not a locked click.

## Place it

```json
"assets": ["../../examples/techniques/0173-towball-angle-joint/model.mpd"]

{"id": "towball-angle-joint", "ref": "0173 - towball-angle-joint.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-122.729, -23.073, -23.127], "stud_axis": [-0.25, -0.965926, -0.066987], "roll": 15.0}}
```

Its colours: 7 Light_Grey, 0 Black, 14 Yellow, 25 Orange. Add `"recolour": {"7": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0173 - towball-angle-joint.ldr` | result | Two modules joined by two ball joints, faces at 30 degrees. | `"under": {"stud_at": [-122.729, -23.073, -23.127], "stud_axis": [-0.25, -0.965926, -0.066987], "roll": 15.0}`; 8 studs fit a host; other parts reach 1 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0173 - towball-module.ldr` | segment | One module on its own, stood upright to show the ball and socket. | `"under": {"stud_at": [13.809, -34.812, 71.093], "stud_axis": "+Z"}`; 8 studs fit a host |

Source: [brick.camp 0173](https://brick.camp/entry/towball-in-socket-angle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0173",
 "title": "Bend two plate stacks 30 degrees on towball joints",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A seamless shallow angle between two plate surfaces, for curves. Each module stacks a socket plate, a towball plate, a 2x2 plate and a 2x4 plate. The two 2x2 stacks sit 2 studs apart along the bend line, so each module's ball snaps into the other's socket. Two ball joints on one line act as a hinge, and the 2x4 faces meet along their edges.",
 "aliases": ["technique:0173"],
 "families": ["technique", "angles"],
 "subjects": ["curved tower wall", "shallow angle plates", "zeppelin hull", "airship skin curve", "30 degree bend", "seamless angled plates", "rounded fuselage", "ball joint hinge", "twelve sided round"],
 "techniques": ["stud tilt 30"],
 "key_parts": ["3020", "3022", "3731", "63082"],
 "section": "0173 - towball-angle-joint.ldr",
 "model": "examples/techniques/0173-towball-angle-joint/model.mpd",
 "model_sha256": "2cd6152bcc3ce97efbc9b11382bf66922b133c1a54865ea272eb74a1d4974a41",
 "parts_digest": "8f5654327b7238c8",
 "preview": "examples/techniques/0173-towball-angle-joint/image.png",
 "source": "https://brick.camp/entry/towball-in-socket-angle/"
}]
```
