# Round spoked wheel with 16 flat hinge brick sides

![Round spoked wheel with 16 flat hinge brick sides](image.png)

- **Need:** A large round wheel or ring with four spokes and a hub
- **How it works:** Locking hinge bricks chain end to end, each turned 22.5 degrees from the last, so 16 of them close a ring, built two studs wide. Four spokes of 2x2 round bricks and plates on axles plug into the side holes of a 4x4 round hub brick, and their end plates press into the undersides of the rim.
- **Numbers:** 16 sides, 22.5 degrees per joint; hinge brick tops lie 160.7 LDU from the centre; rim 40 LDU wide, two layers 20 LDU apart; each spoke is 3 round bricks and 3 round plates, 96 LDU, on an axle 5.
- **Key parts:** 30386 rim segment whose toothed hinge ends lock at 22.5 degrees to the next one; 6222 4x4 round hub with side holes that take the spoke axles; 3941 spoke body, 2x2 round brick; 4032a spacer plate between spoke bricks, also seats the spoke on the rim; 32073 axle 5 that keeps each spoke straight and plugs into the hub
- **Mount:** The wheel stands upright in the X-Y plane. Attach through the hub, whose studs face -Z and which has a central axle hole. Rim studs face outward and are free.
- **Adapt:** Change the number of rim bricks and the spoke length together; keep each joint a multiple of 22.5 degrees so the ring closes, for example 8 sides at 45 degrees.
- **Care:** Hinge brick positions on the slanted segments are rounded; do not expect exact grid coordinates there.

## Place it

```json
"assets": ["../../examples/techniques/0101-hinge-spoked-wheel/model.mpd"]

{"id": "hinge-spoked-wheel", "ref": "0101.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-139.573, 42.238, 23], "socket_axis": "+Z"}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red, 0 Black. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0101.ldr` | result | 16-sided wheel of locking hinge bricks with four round spokes and a hub | `"on": {"socket_at": [-139.573, 42.238, 23], "socket_axis": "+Z"}`; 12 undersides fit a host; other parts reach 7.2 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |

Source: [brick.camp 0101](https://brick.camp/entry/set-7041-wheel/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0101",
 "title": "Round spoked wheel with 16 flat hinge brick sides",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A large round wheel or ring with four spokes and a hub. Locking hinge bricks chain end to end, each turned 22.5 degrees from the last, so 16 of them close a ring, built two studs wide. Four spokes of 2x2 round bricks and plates on axles plug into the side holes of a 4x4 round hub brick, and their end plates press into the undersides of the rim.",
 "aliases": ["technique:0101"],
 "families": ["technique", "rings"],
 "subjects": ["big round wheel with spokes", "steering wheel or ship's wheel", "large circle ring from hinges", "16 sided polygon ring", "ferris wheel or water wheel rim", "round window frame with cross bars", "stargate or portal ring", "22.5 degree segments"],
 "techniques": ["stud tilt 23", "stud tilt 45", "stud tilt 68", "stud tilt 90", "polygon 16", "circle"],
 "key_parts": ["30386", "32073", "3941", "4032a", "6222"],
 "section": "0101.ldr",
 "model": "examples/techniques/0101-hinge-spoked-wheel/model.mpd",
 "model_sha256": "711111a7c3b48e4ca471e2285e15e6fd4811939b7d9ae373866b66908655ec52",
 "parts_digest": "9da13e003d4cbe7d",
 "preview": "examples/techniques/0101-hinge-spoked-wheel/image.png",
 "source": "https://brick.camp/entry/set-7041-wheel/"
}]
```
