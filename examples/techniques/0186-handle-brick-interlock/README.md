# Sideways handle brick rows meshed back to back

![Sideways handle brick rows meshed back to back](image.png)

- **Need:** two sideways brick rows facing apart, meshed by their handles
- **How it works:** Two rows of 1x2 handle bricks lie sideways, each row stacked stud to socket. One row turns its handles up and the other down, with a half-brick shift, so the handles mesh alternately between the rows.
- **Numbers:** Studs tilted 90 degrees. Pitch 24 LDU along a row. Rows shifted 12 LDU. Brick centres 37 LDU apart, leaving 17 LDU between the bodies. Shown: 6 bricks per row, 156 LDU long, 57 LDU high.
- **Key parts:** 30236 1x2 brick with handle: stacks sideways and meshes with the opposite row
- **Mount:** The ends of each row give studs facing along the row at one end and sockets at the other; the outer faces of the rows have no studs.
- **Adapt:** Add bricks in pairs, one per row, every 24 LDU; keep the 12 LDU shift.
- **Care:** No stud or clip joins the two rows; they only mesh at the handles.

## Place it

```json
"assets": ["../../examples/techniques/0186-handle-brick-interlock/model.mpd"]

{"id": "handle-brick-interlock", "ref": "0186.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-24, -17, -87], "socket_axis": "-X"}}
```

Its colours: 47 Trans_Clear, 25 Orange, 14 Yellow. Add `"recolour": {"47": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0186.ldr` | result | Two meshed rows of six sideways handle bricks; two bricks of each row are coloured. | `"on": {"socket_at": [-24, -17, -87], "socket_axis": "-X"}`; 2 undersides fit a host; keep X -10 to 26, Z -10 to 30 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0186](https://brick.camp/entry/brick-1x2-with-handle-interlocked/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0186",
 "title": "Sideways handle brick rows meshed back to back",
 "kind": "technique",
 "scope": "construction",
 "lesson": "two sideways brick rows facing apart, meshed by their handles. Two rows of 1x2 handle bricks lie sideways, each row stacked stud to socket. One row turns its handles up and the other down, with a half-brick shift, so the handles mesh alternately between the rows.",
 "aliases": ["technique:0186"],
 "families": ["technique", "mechanisms"],
 "subjects": ["interlocking handle bricks", "two layers locked without studs", "sideways brick rows back to back", "half plate shift between rows", "zipper like brick joint", "gap filled with bars", "thin wall core detail"],
 "techniques": [],
 "key_parts": ["30236"],
 "section": "0186.ldr",
 "model": "examples/techniques/0186-handle-brick-interlock/model.mpd",
 "model_sha256": "67bf756cacbda9ba65d0c70bcd5ffa15866bf88bb86b4763da39f28626530164",
 "parts_digest": "adf39363f7065a10",
 "preview": "examples/techniques/0186-handle-brick-interlock/image.png",
 "source": "https://brick.camp/entry/brick-1x2-with-handle-interlocked/"
}]
```
