# Cube of headlight bricks with studs on all faces

![Cube of headlight bricks with studs on all faces](image.png)

- **Need:** a tiny 2x2x2 cube with studs pointing every way
- **How it works:** Eight headlight bricks interlock, each one's front stud plugging into the underside or back of a neighbour. Turned into six directions they close into a cube, made of two halves of four bricks each.
- **Numbers:** Studs tilted 90 and 180 degrees. Cube body 40 x 40 x 40 LDU, excluding studs. 8 bricks in two halves of 4. Top and bottom carry 2 outward studs each, each of the four sides 1.
- **Key parts:** 4070 the only part; studs and sockets on several faces let the bricks turn each other
- **Mount:** Free studs point out of every face, and several open sockets and headlight recesses remain for attaching more parts.
- **Adapt:** The colours only mark the alternating bricks. All eight positions and directions must stay as built for the cube to close.

## Place it

```json
"assets": ["../../examples/techniques/0017-headlight-brick-cube/model.mpd"]

{"id": "headlight-brick-cube", "ref": "0017 - headlight-brick-cube.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [0, 0, 0]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0017 - headlight-brick-cube.ldr` | result | Complete cube of eight headlight bricks. | `"under": {"stud_at": [0, 0, 0]}`; 2 studs fit a host |
| `0017 - half-cube-a.ldr` | segment | One half of four bricks on its own. | `"on": {"socket_at": [36.828, -26, 18], "socket_axis": [-0.999999, 0.0, 0.0]}`; 1 underside fits a host |
| `0017 - half-cube-b.ldr` | segment | The other half of four bricks on its own. | `"on": {"socket_at": [-16, -26, -30], "socket_axis": [0.999999, 0.0, 0.0]}`; 1 underside fits a host |

Source: [brick.camp 0017](https://brick.camp/entry/headlight-cube/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0017",
 "title": "Cube of headlight bricks with studs on all faces",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a tiny 2x2x2 cube with studs pointing every way. Eight headlight bricks interlock, each one's front stud plugging into the underside or back of a neighbour. Turned into six directions they close into a cube, made of two halves of four bricks each.",
 "aliases": ["technique:0017"],
 "families": ["technique", "solids"],
 "subjects": ["small cube with studs all around", "headlight brick cube", "interlocking brick puzzle cube", "studs in every direction", "compact SNOT core", "single part type cube", "dice or crate block", "hub for building outward"],
 "techniques": ["stud tilt 90", "stud tilt 180", "polyhedron 8"],
 "key_parts": ["4070"],
 "section": "0017 - headlight-brick-cube.ldr",
 "model": "examples/techniques/0017-headlight-brick-cube/model.mpd",
 "model_sha256": "fdbcc838286f8a68811407034b474d0a13e4dad915345439bac6712a511becb6",
 "parts_digest": "7d863bf7f8d4e727",
 "preview": "examples/techniques/0017-headlight-brick-cube/image.png",
 "source": "https://brick.camp/entry/headlight-cube/"
}]
```
