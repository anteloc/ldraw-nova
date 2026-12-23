# Right triangle frame with 45 degree A-plates

![Right triangle frame with 45 degree A-plates](image.png)

- **Need:** a wall or frame running diagonally at 45 degrees
- **How it works:** Two 1 x 12 bricks make the square sides and a 1 x 16 brick the diagonal. A corner plate locks the right angle, and two plates with a built-in 45 degree arm sit across the other corners, their studs-up straight arm on one side brick and the angled arm on the diagonal.
- **Numbers:** Angles 90, 45 and 45 degrees. Side bricks 12 studs (240 LDU), diagonal brick 16 studs (320 LDU). Right-angle brick centrelines meet the diagonal centreline 274.33 LDU along each side. About 14 x 14 studs in plan, 4 plates (32 LDU) high without studs.
- **Key parts:** 15706 1 x 4 plate with a second 1 x 4 arm at 45 degrees, locks an acute corner; 30503 4 x 4 plate without corner, locks the right angle; 6112 1 x 12 brick, a square side; 2465 1 x 16 brick, the diagonal side
- **Mount:** Stud side is up. The studs on the corner plates and on the uncovered brick tops are free, and the brick undersides can sit on a base where they line up with its grid; the diagonal is off grid.
- **Adapt:** Change the side and diagonal brick lengths together, keeping the diagonal about 1.414 times the side centreline length. Two triangles can make a square, and the A-plate corners work for any 45 degree turn.
- **Care:** The diagonal brick is off the stud grid; fasten it through the angled arms and do not expect all its studs or tubes to meet a base.

## Place it

```json
"assets": ["../../examples/techniques/0226-a-plate-right-triangle/model.mpd"]

{"id": "a-plate-right-triangle", "ref": "0226.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, 0, -90]}}
```

Its colours: 15 White, 0 Black. Add `"recolour": {"15": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0226.ldr` | result | Isosceles right triangle of three bricks tied at the corners by plates. | `"on": {"socket_at": [0, 0, -90]}`; 24 undersides fit a host; keep X -70 to 205, Z -10 to 251 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0226](https://brick.camp/entry/12-12-17-triangle-with-a-shaped-plates/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0226",
 "title": "Right triangle frame with 45 degree A-plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a wall or frame running diagonally at 45 degrees. Two 1 x 12 bricks make the square sides and a 1 x 16 brick the diagonal. A corner plate locks the right angle, and two plates with a built-in 45 degree arm sit across the other corners, their studs-up straight arm on one side brick and the angled arm on the diagonal.",
 "aliases": ["technique:0226"],
 "families": ["technique", "rings"],
 "subjects": ["diagonal wall 45 degrees", "triangle frame", "angled corner without hinges", "A-frame plate technique", "chamfered corner", "roof gable or truss shape", "triangular tower footprint", "diagonal hull line"],
 "techniques": ["stud turn 45", "polygon 3"],
 "key_parts": ["15706", "2465", "30503", "6112"],
 "section": "0226.ldr",
 "model": "examples/techniques/0226-a-plate-right-triangle/model.mpd",
 "model_sha256": "1b32b732cfd230cc83195ba94ecb5d6c632a64871a3cb401863931f96268c3d1",
 "parts_digest": "a13e608afb97af5a",
 "preview": "examples/techniques/0226-a-plate-right-triangle/image.png",
 "source": "https://brick.camp/entry/12-12-17-triangle-with-a-shaped-plates/"
}]
```
