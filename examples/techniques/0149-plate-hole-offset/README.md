# Plate with end hole centres a stud between two

![Plate with end hole centres a stud between two](image.png)

- **Need:** Join a one-wide row centred under a two-wide plate
- **How it works:** The rounded plate takes four studs of a two-wide plate under its square end. The hole at its rounded tip takes the end stud of a one-wide plate on the centre line, so the narrow row sits half a stud across from the wide plate's grid.
- **Numbers:** The one-wide row is shifted 10 LDU from the two-wide plate's stud grid. The hole centre is 20 LDU beyond the nearest stud row, 30 LDU from the middle of the four studs. The holed plate is 2 x 3 studs, 8 LDU high.
- **Key parts:** 3176 rounded plate whose tip hole lies on the centre line; 3623 1x3 plate, the centred narrow row; 3020 2x4 plate, the wide part
- **Mount:** The four studs on top of the holed plate are free, studs up. The other studs and undersides of the two lower plates are free too.
- **Adapt:** Lengthen the narrow row or the wide plate freely; they must stay end to end in one layer with the holed plate over the join.

## Place it

```json
"assets": ["../../examples/techniques/0149-plate-hole-offset/model.mpd"]

{"id": "plate-hole-offset", "ref": "0149.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [10, 40, 45]}}
```

Its colours: 47 Trans_Clear, 25 Orange. Add `"recolour": {"47": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0149.ldr` | result | Orange holed plate joining a clear 2x4 plate and a centred clear 1x3 plate. | `"on": {"socket_at": [10, 40, 45]}`; 8 undersides fit a host; keep X -30 to 10, Z -90 to 50 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0149](https://brick.camp/entry/plate-3x2-with-hole/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0149",
 "title": "Plate with end hole centres a stud between two",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Join a one-wide row centred under a two-wide plate. The rounded plate takes four studs of a two-wide plate under its square end. The hole at its rounded tip takes the end stud of a one-wide plate on the centre line, so the narrow row sits half a stud across from the wide plate's grid.",
 "aliases": ["technique:0149"],
 "families": ["technique", "offsets"],
 "subjects": ["centre a narrow beam under a wide plate", "half stud offset join", "one wide tail on two wide body", "towbar or coupling plate", "rounded plate with hole", "boom or mast in the middle", "taper two studs to one"],
 "techniques": ["stud shift 10"],
 "key_parts": ["3020", "3176", "3623"],
 "section": "0149.ldr",
 "model": "examples/techniques/0149-plate-hole-offset/model.mpd",
 "model_sha256": "5e476c97918d35d8d40e050a27c1469c4ad00bf6b3d1bb39164ae1c3ca7183e8",
 "parts_digest": "f115a40aad9a4642",
 "preview": "examples/techniques/0149-plate-hole-offset/image.png",
 "source": "https://brick.camp/entry/plate-3x2-with-hole/"
}]
```
