# Octagonal ring from eight A-shaped angle plates

![Octagonal ring from eight A-shaped angle plates](image.png)

- **Need:** close the corners of an octagon tower or spoked eight-sided ring
- **How it works:** Four A-shaped plates, each two 1 x 4 arms at 45 degrees with a crossbar, sit at quarter turns, and four more sit one plate higher, turned 45 degrees from them. Each upper arm sits on the four studs of a lower arm, so the crossbars alternate between the two layers and close an octagon.
- **Numbers:** 8 sides, studs turned 45 degrees, 8 radial arms. About 11 studs across and 2 plates (16 LDU) high, with a small octagonal hole in the middle.
- **Key parts:** 15706 two 1 x 4 plates joined at 45 degrees; four per layer make the eight sides
- **Mount:** Upper arms offer studs facing up, four along each spoke; lower undersides are free. It lies flat, studs up.
- **Adapt:** Stack repeated pairs of layers for a tall eight-sided tower. The 45 degree turn between layers must stay.
- **Care:** The studs on the diagonal arms are off the square grid.

## Place it

```json
"assets": ["../../examples/techniques/0201-a-plate-octagon/model.mpd"]

{"id": "a-plate-octagon", "ref": "0201.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-33, 8, -48]}}
```

Its colours: 72 Dark_Bluish_Grey, 0 Black. Add `"recolour": {"72": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0201.ldr` | result | Two-layer eight-spoked octagon ring. | `"on": {"socket_at": [-33, 8, -48]}`; 4 undersides fit a host; keep X -30 to 180, Z -105 to 105 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0201](https://brick.camp/entry/a-plate-octagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0201",
 "title": "Octagonal ring from eight A-shaped angle plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "close the corners of an octagon tower or spoked eight-sided ring. Four A-shaped plates, each two 1 x 4 arms at 45 degrees with a crossbar, sit at quarter turns, and four more sit one plate higher, turned 45 degrees from them. Each upper arm sits on the four studs of a lower arm, so the crossbars alternate between the two layers and close an octagon.",
 "aliases": ["technique:0201"],
 "families": ["technique", "rings"],
 "subjects": ["octagon floor", "eight sided tower corner", "octagonal frame", "star with eight points", "ship's wheel shape", "45 degree angled walls", "gazebo roof base", "spoked ring"],
 "techniques": ["stud turn 45", "polygon 8", "star 8"],
 "key_parts": ["15706"],
 "section": "0201.ldr",
 "model": "examples/techniques/0201-a-plate-octagon/model.mpd",
 "model_sha256": "3423e0915323fcb736b1d93a3c10aff55c60e0e0bde1154df39aed79ff0cff77",
 "parts_digest": "2b29e7c5387f0efc",
 "preview": "examples/techniques/0201-a-plate-octagon/image.png",
 "source": "https://brick.camp/entry/a-plate-octagon/"
}]
```
