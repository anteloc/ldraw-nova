# 6-wide octagon from clipped cheese slopes

![6-wide octagon from clipped cheese slopes](image.png)

- **Need:** A small regular octagon about 6 studs across
- **How it works:** A 2 x 2 plate with an octagonal bar frame takes two upright U-clip plates on each of its eight bars, back to back. A cheese slope on each plate's stud tapers that side towards the corner.
- **Numbers:** 8 sides at 45 degrees; about 120 LDU (6 studs) across; 20 LDU (1 stud) high; 2 clips and 2 slopes per side; the two clip plates of a side are centred 8 LDU either side of its centre line.
- **Key parts:** 75937 Central 2 x 2 plate with octagonal bar frame; 4085c Vertical U-clip plates, two per side; 54200 Cheese slopes that shape the corners
- **Mount:** The central frame has 4 free studs on top, a free underside and a centre axle hole, so it stacks on the grid like a 2 x 2 plate.
- **Adapt:** Stack several on an axle or studs for a taller drum, or recolour the slopes. Keep two clips per bar.

## Place it

```json
"assets": ["../../examples/techniques/0241-cheese-clip-octagon/model.mpd"]

{"id": "cheese-clip-octagon", "ref": "0241.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 0, -10]}}
```

Its colours: 14 Yellow, 4 Red, 25 Orange, 47 Trans_Clear, 0 Black. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0241.ldr` | result | Octagonal disc of 16 clipped cheese slopes round a bar frame. | `"on": {"socket_at": [-10, 0, -10]}`; 4 undersides fit a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0241](https://brick.camp/entry/cheese-clipped-to-octagonal-bar-holder/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0241",
 "title": "6-wide octagon from clipped cheese slopes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A small regular octagon about 6 studs across. A 2 x 2 plate with an octagonal bar frame takes two upright U-clip plates on each of its eight bars, back to back. A cheese slope on each plate's stud tapers that side towards the corner.",
 "aliases": ["technique:0241"],
 "families": ["technique", "rings"],
 "subjects": ["octagon 6 wide", "small round disc", "wheel or hatch", "round table or tower ring", "engine nozzle ring", "cheese slope circle", "8 sided medallion"],
 "techniques": ["polygon 8"],
 "key_parts": ["4085c", "54200", "75937"],
 "section": "0241.ldr",
 "model": "examples/techniques/0241-cheese-clip-octagon/model.mpd",
 "model_sha256": "3f313ca7152ff2da1e11f42540aa029d2eb4f525298e8b580d87293f32312367",
 "parts_digest": "3b9f0b7c7423aeb1",
 "preview": "examples/techniques/0241-cheese-clip-octagon/image.png",
 "source": "https://brick.camp/entry/cheese-clipped-to-octagonal-bar-holder/"
}]
```
