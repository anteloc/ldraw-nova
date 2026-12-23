# Hinge bricks form a square with studs five ways

![Hinge bricks form a square with studs five ways](image.png)

- **Need:** A compact square block with studs facing four sides and up
- **How it works:** Four 1 x 2 locking hinge bricks lie on their sides in a square, studs outward, with their fingers interleaved at the corners. Two headlight bricks fill the middle, studs up, and their front studs hold two of the hinge bricks, so five directions carry studs.
- **Numbers:** Four 90 degree corners. Each outer stud face is 40 LDU from the centre, so 80 x 80 LDU (4 x 4 studs) between faces; 24 LDU (3 plates) high including the headlight bricks, the hinge ring itself 20 LDU thick. Two studs per side and two on top.
- **Key parts:** 30386 locking hinge brick forming one side of the square; 4070 headlight bricks filling the centre with studs up
- **Mount:** Outer studs on four sides and two on top are free. The underside is the sixth side and has no studs.
- **Adapt:** Recolour, or use the four side stud pairs for panels. The 40 LDU centre-to-face distance is set by the hinge bricks and their 90 degree corners.
- **Care:** Finger ends stick out past the corners, so side panels must clear them. The author says it is really hard to take apart. The headlight bricks reach 4 LDU below the ring.

## Place it

```json
"assets": ["../../examples/techniques/0143-hinge-square-five-sides/model.mpd"]

{"id": "hinge-square-five-sides", "ref": "0143.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [10, 14, -40]}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0143.ldr` | result | Square of four hinge bricks around two headlight bricks, studs on five sides. | `"on": {"socket_at": [10, 14, -40]}`; 2 undersides fit a host |

Source: [brick.camp 0143](https://brick.camp/entry/headlights-in-hinge-square/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0143",
 "title": "Hinge bricks form a square with studs five ways",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A compact square block with studs facing four sides and up. Four 1 x 2 locking hinge bricks lie on their sides in a square, studs outward, with their fingers interleaved at the corners. Two headlight bricks fill the middle, studs up, and their front studs hold two of the hinge bricks, so five directions carry studs.",
 "aliases": ["technique:0143"],
 "families": ["technique", "directions"],
 "subjects": ["studs on five sides", "SNOT cube core", "studs facing every direction", "square hub", "core for a small cube building", "four way sideways studs", "square ring of locking hinges"],
 "techniques": ["stud tilt 90", "stud tilt 180", "polygon 4"],
 "key_parts": ["30386", "4070"],
 "section": "0143.ldr",
 "model": "examples/techniques/0143-hinge-square-five-sides/model.mpd",
 "model_sha256": "93d8221b62366f4d13cedc8659821cd54c02de1a2a1e8b9ad77c74572e6c3045",
 "parts_digest": "3291bb2ff8d015c3",
 "preview": "examples/techniques/0143-hinge-square-five-sides/image.png",
 "source": "https://brick.camp/entry/headlights-in-hinge-square/"
}]
```
