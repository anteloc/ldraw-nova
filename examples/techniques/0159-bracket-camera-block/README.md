# Interlocked brackets with studs top and bottom

![Interlocked brackets with studs top and bottom](image.png)

- **Need:** small block with studs up, down and sideways, using brackets
- **How it works:** A 1 x 2 side-stud camera brick sits on the flange studs of a 1 x 2 - 1 x 2 down bracket to make an L-shaped pair. Two such pairs, one turned half a turn, lock together by each camera brick's studs entering the other bracket's underside.
- **Numbers:** Studs turned 90 and 180 degrees. Block 40 x 40 LDU in plan, 28 LDU between the upper and lower stud faces (3.5 plates). The two end studs on one face are 40 LDU apart and 8 LDU out of level. 4 parts.
- **Key parts:** 99781 its flange holds one camera brick and its plate takes the other's studs; 4595 gives the studs on the sides and ends
- **Mount:** Four studs face up and four down; the camera bricks also offer studs on the end faces for further parts.
- **Adapt:** Use a single pair as an L-shaped side-stud piece, or the double block where a 3.5 plate spacing between stud faces is needed.
- **Care:** The connection is very tight.

## Place it

```json
"assets": ["../../examples/techniques/0159-bracket-camera-block/model.mpd"]

{"id": "bracket-camera-block", "ref": "0159 - bracket-camera-block.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-6, 7, -36], "socket_axis": "-Z"}}
```

Its colours: 0 Black, 25 Orange. Add `"recolour": {"0": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0159 - bracket-camera-block.ldr` | result | Two bracket and camera brick pairs interlocked, with studs up, down and at the ends. | `"on": {"socket_at": [-6, 7, -36], "socket_axis": "-Z"}`; 1 underside fits a host; keep X -10 to 30, Z -10 to 18 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0159 - single-pair.ldr` | segment | One camera brick on one bracket, the repeated half. | `"on": {"socket_at": [-31, -47, -62], "socket_axis": "-Z"}`; 1 underside fits a host |
| `0159 - single-pair-turned.ldr` | other view | The same half pair turned to show the bracket's underside and flange. | – |

Source: [brick.camp 0159](https://brick.camp/entry/brick-camera-bracket-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0159",
 "title": "Interlocked brackets with studs top and bottom",
 "kind": "technique",
 "scope": "construction",
 "lesson": "small block with studs up, down and sideways, using brackets. A 1 x 2 side-stud camera brick sits on the flange studs of a 1 x 2 - 1 x 2 down bracket to make an L-shaped pair. Two such pairs, one turned half a turn, lock together by each camera brick's studs entering the other bracket's underside.",
 "aliases": ["technique:0159"],
 "families": ["technique", "directions"],
 "subjects": ["studs on top and bottom", "half plate offset", "bracket and brick sideways", "studs in many directions", "compact snot cube", "camera brick trick", "double sided building core", "engine or greeble block"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["4595", "99781"],
 "section": "0159 - bracket-camera-block.ldr",
 "model": "examples/techniques/0159-bracket-camera-block/model.mpd",
 "model_sha256": "4f23106ddf1add3385f13b0e5200c08343d17915a0001049974bfa02ebffd61d",
 "parts_digest": "e43fc601bd4a1df9",
 "preview": "examples/techniques/0159-bracket-camera-block/image.png",
 "source": "https://brick.camp/entry/brick-camera-bracket-snot/"
}]
```
