# Brick wall with mortar lines from side-stud tiles

![Brick wall with mortar lines from side-stud tiles](image.png)

- **Need:** A wall face that looks like real small bricks with joints
- **How it works:** Each course alternates 1x1 bricks with a side stud and plain 1x1 bricks, staggered from course to course. 1x2 tiles, with a 1x1 tile at alternate ends, hang on those side studs and are slid to leave narrow gaps in a running bond.
- **Numbers:** tile pitch 45 LDU with 5 LDU upright gaps; course pitch 24 LDU with 4 LDU gaps; tile face 8 LDU proud of the bricks; wall 200 LDU (10 studs) wide, 6 courses between two 1x10 plates, 160 LDU high.
- **Key parts:** 87087 1x1 brick with side stud that holds a tile; 3005 plain 1x1 brick between side-stud bricks; 3069b 1x2 tile seen as one small brick; 3070a 1x1 tile as the half brick at a row end; 4477 1x10 plate capping bottom and top
- **Mount:** Upright wall with the tiled face toward -Z. Studs on the top plate and the underside of the bottom plate are free.
- **Adapt:** Widen with longer plates and more bricks, add courses in pairs; keep the alternating side-stud bricks and the 5 LDU tile gaps.
- **Care:** Each 1x2 tile hangs on one stud and is slid along it. `ldraw-mujoco` calls such tiles misaligned, and the model that contains them fails. For a wall that passes, leave the tiles on normal stud positions in running bond and use bricks with a side stud everywhere (87087, 11211, 30414): the 4 LDU gaps between courses stay, the upright gaps close.

## Place it

```json
"assets": ["../../examples/techniques/0109-tiled-brick-wall/model.mpd"]

{"id": "tiled-brick-wall", "ref": "0109.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 8, 0]}}
```

Its colours: 14 Yellow, 25 Orange, 57 Trans_Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0109.ldr` | result | Wall of side-stud bricks faced with staggered tiles, upper courses left bare | `"on": {"socket_at": [-10, 8, 0]}`; 10 undersides fit a host |

Source: [brick.camp 0109](https://brick.camp/entry/marakoeschtras-wall/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0109",
 "title": "Brick wall with mortar lines from side-stud tiles",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A wall face that looks like real small bricks with joints. Each course alternates 1x1 bricks with a side stud and plain 1x1 bricks, staggered from course to course. 1x2 tiles, with a 1x1 tile at alternate ends, hang on those side studs and are slid to leave narrow gaps in a running bond.",
 "aliases": ["technique:0109"],
 "families": ["technique", "surfaces"],
 "subjects": ["realistic brick wall", "masonry texture with mortar gaps", "small bricks facade", "house wall with brickwork", "chimney or factory wall", "running bond pattern", "tiles on side studs wall"],
 "techniques": [],
 "key_parts": ["3005", "3069b", "3070a", "4477", "87087"],
 "section": "0109.ldr",
 "model": "examples/techniques/0109-tiled-brick-wall/model.mpd",
 "model_sha256": "8fe91228497b376c2e62821a195fd1c750b4661e35ac4decba2ad1ccfc8f27de",
 "parts_digest": "383044374c0e61ba",
 "preview": "examples/techniques/0109-tiled-brick-wall/image.png",
 "source": "https://brick.camp/entry/marakoeschtras-wall/"
}]
```
