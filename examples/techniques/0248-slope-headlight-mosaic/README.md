# Pinwheel floor mosaic from slopes on their sides

![Pinwheel floor mosaic from slopes on their sides](image.png)

- **Need:** A geometric tiled floor with diagonal pattern and no studs
- **How it works:** A headlight brick, an inverted 45 degree slope and a 45 degree slope join stud into socket in a chain, lying on their sides so their profiles make the top face. The last stud of each chain enters the back hole of the next headlight brick, so four chains close into a square, and headlight studs tie neighbouring squares together.
- **Numbers:** Square unit of 12 parts, 88 x 88 LDU; four units give 176 x 176 LDU; 20 LDU thick; diagonals at 45 degrees; chains turned 90 degrees to each other.
- **Key parts:** 3040b 45 degree slope seen side-on; 3665b inverted slope seen side-on, completes the diagonal; 4070 headlight brick forming the square dots and linking units
- **Mount:** The pattern faces up and is stud-free; drop the panel into a recessed floor framed by walls or plates, since its outer studs and sockets face sideways.
- **Adapt:** Repeat the unit at 88 LDU pitch in both directions and change colours; 88 is off the stud grid, so size the recess to multiples of it.
- **Care:** The panel has no base of its own, and small square holes remain where diagonals meet. The checks do not recognise a stud in the back hole of a headlight brick as a joint.

## Place it

```json
"assets": ["../../examples/techniques/0248-slope-headlight-mosaic/model.mpd"]

{"id": "slope-headlight-mosaic", "ref": "0248.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, -10, 92], "socket_axis": "+Z"}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0248.ldr` | result | Two by two pinwheel units forming octagon-like and square motifs. | `"on": {"socket_at": [-10, -10, 92], "socket_axis": "+Z"}`; 1 underside fits a host; keep X -10 to 98, Z -10 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0248](https://brick.camp/entry/slope-headlight-tiling/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0248",
 "title": "Pinwheel floor mosaic from slopes on their sides",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A geometric tiled floor with diagonal pattern and no studs. A headlight brick, an inverted 45 degree slope and a 45 degree slope join stud into socket in a chain, lying on their sides so their profiles make the top face. The last stud of each chain enters the back hole of the next headlight brick, so four chains close into a square, and headlight studs tie neighbouring squares together.",
 "aliases": ["technique:0248"],
 "families": ["technique", "surfaces"],
 "subjects": ["mosaic floor", "geometric floor pattern", "temple floor tiles", "octagon pattern", "slopes on their sides", "pinwheel tiling", "palace interior floor"],
 "techniques": ["stud tilt 90", "stud tilt 180", "polygon 4"],
 "key_parts": ["3040b", "3665b", "4070"],
 "section": "0248.ldr",
 "model": "examples/techniques/0248-slope-headlight-mosaic/model.mpd",
 "model_sha256": "352535778b44a59b865813d95805225ffd3f6f0aac07be2341e8e5f95085d9f2",
 "parts_digest": "d8a26ad1e5008cc6",
 "preview": "examples/techniques/0248-slope-headlight-mosaic/image.png",
 "source": "https://brick.camp/entry/slope-headlight-tiling/"
}]
```
