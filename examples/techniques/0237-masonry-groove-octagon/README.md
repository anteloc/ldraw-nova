# Octagon column with plates in masonry grooves

![Octagon column with plates in masonry grooves](image.png)

- **Need:** An eight-sided post with diagonal faces at 45 degrees
- **How it works:** Four masonry-profile 1 x 2 bricks stand upright on the side studs of a 1 x 1 brick, facing the four directions. Upright 1 x 2 plates fill the diagonals, their edges held in the masonry grooves of the two neighbouring bricks.
- **Numbers:** 8 faces at 45 degree steps, each 20 wide and 40 high; straight faces 34 LDU from the axis, diagonal faces 29 LDU; 68 LDU across without studs, 76 with.
- **Key parts:** 98283 Masonry bricks whose grooves trap the plate edges; 4733 Centre brick with studs on four sides; 3023b Diagonal face plates held only in the grooves
- **Mount:** The core brick has a free stud on top and a free underside. Each of the 8 faces shows 2 studs outward; the masonry bricks' lower sockets face inward.
- **Adapt:** Recolour the plates for stripes. The 1 x 2 face size and groove positions fix the diagonal distance.
- **Care:** The diagonal plates are wedged in the grooves, not stud-connected. The outline is not a regular octagon: diagonals sit 5 LDU deeper.

## Place it

```json
"assets": ["../../examples/techniques/0237-masonry-groove-octagon/model.mpd"]

{"id": "masonry-groove-octagon", "ref": "0237.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, -15.778, 0]}}
```

Its colours: 72 Dark_Bluish_Grey, 14 Yellow, 0 Black. Add `"recolour": {"72": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0237.ldr` | result | Black core, four upright masonry bricks and four diagonal yellow plates. | `"on": {"socket_at": [0, -15.778, 0]}`; 1 underside fits a host; other parts reach 16 LDU past it, so join through 3 stacked 1 x 1 round plates (85861) |

Source: [brick.camp 0237](https://brick.camp/entry/plate-in-masonry-grooves/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0237",
 "title": "Octagon column with plates in masonry grooves",
 "kind": "technique",
 "scope": "construction",
 "lesson": "An eight-sided post with diagonal faces at 45 degrees. Four masonry-profile 1 x 2 bricks stand upright on the side studs of a 1 x 1 brick, facing the four directions. Upright 1 x 2 plates fill the diagonals, their edges held in the masonry grooves of the two neighbouring bricks.",
 "aliases": ["technique:0237"],
 "families": ["technique", "rings"],
 "subjects": ["octagonal pillar", "eight sided column", "45 degree faces on small post", "studs in eight directions", "small round tower core", "thruster or engine nacelle", "plate wedged in brick grooves"],
 "techniques": ["stud tilt 45", "stud tilt 90", "stud tilt 135", "stud tilt 180", "polygon 8"],
 "key_parts": ["3023b", "4733", "98283"],
 "section": "0237.ldr",
 "model": "examples/techniques/0237-masonry-groove-octagon/model.mpd",
 "model_sha256": "58487978d5da61ff6876d30ed1d3ecec667fc34f770c55b0716ba64ca3fded6a",
 "parts_digest": "d28659b428bb510b",
 "preview": "examples/techniques/0237-masonry-groove-octagon/image.png",
 "source": "https://brick.camp/entry/plate-in-masonry-grooves/"
}]
```
