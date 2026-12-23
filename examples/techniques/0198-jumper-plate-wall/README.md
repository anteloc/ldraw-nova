# Plate wall bonded in half steps with jumper plates

![Plate wall bonded in half steps with jumper plates](image.png)

- **Need:** two-stud wall with fine staggered brickwork, finished on both sides
- **How it works:** Each unit is a plain 2 x 2 plate lying on a 2 x 2 jumper plate. The units are laid in running bond, one stud out of step, and each jumper takes two studs from each of the two plain plates below it, locking the rows together.
- **Numbers:** 38 units (76 parts) in 7 rows of 16 LDU: 112 LDU high, 2 studs deep, 12 studs long including the stepped ends. Rows are alternately 10 and 12 studs long; bond offset 1 stud.
- **Key parts:** 3022 plain plate on top of each unit; its studs lock into the jumper of the row above; 87580 jumper under each plate; bridges two plates of the row below
- **Mount:** The bottom row gives a flat 10 by 2 stud underside; top studs are free on the top row and on the protruding ends of the longer rows. Upright is as shown.
- **Adapt:** Lengthen by 2-stud units per row; add rows 16 LDU each, shifting one stud every time. Trim or fill the stepped ends.
- **Care:** Within a unit only the jumper's one centre stud holds the plate above; the strength comes from the joints between rows.

## Place it

```json
"assets": ["../../examples/techniques/0198-jumper-plate-wall/model.mpd"]

{"id": "jumper-plate-wall", "ref": "0198.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 48, -10]}}
```

Its colours: 19 Tan. Add `"recolour": {"19": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0198.ldr` | result | Running-bond wall of seven two-plate rows with stepped ends. | `"on": {"socket_at": [-10, 48, -10]}`; 20 undersides fit a host |

Source: [brick.camp 0198](https://brick.camp/entry/jumper-2x2-plate-2x2-wall/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0198",
 "title": "Plate wall bonded in half steps with jumper plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "two-stud wall with fine staggered brickwork, finished on both sides. Each unit is a plain 2 x 2 plate lying on a 2 x 2 jumper plate. The units are laid in running bond, one stud out of step, and each jumper takes two studs from each of the two plain plates below it, locking the rows together.",
 "aliases": ["technique:0198"],
 "families": ["technique", "surfaces"],
 "subjects": ["brick pattern wall", "thin staggered stonework", "wall with horizontal lines", "plank or siding wall", "double sided wall", "layered sandstone wall", "castle wall texture"],
 "techniques": [],
 "key_parts": ["3022", "87580"],
 "section": "0198.ldr",
 "model": "examples/techniques/0198-jumper-plate-wall/model.mpd",
 "model_sha256": "62f9cc6ccdc94a613acef46ead831c060ee9ec2ad40e4262bb68a024373d80ee",
 "parts_digest": "f87fb29c48c3d8b8",
 "preview": "examples/techniques/0198-jumper-plate-wall/image.png",
 "source": "https://brick.camp/entry/jumper-2x2-plate-2x2-wall/"
}]
```
