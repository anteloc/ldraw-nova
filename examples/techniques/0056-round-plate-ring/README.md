# Nine-sided ring from 2 x 2 round plates

![Nine-sided ring from 2 x 2 round plates](image.png)

- **Need:** organic round ring using only round plates
- **How it works:** Each segment is two 2 x 2 round plates, the upper one shifted one stud on the lower so that they share two studs. Segments repeat every 40 degrees around a circle, neighbours overlapping at different heights, and a second pair of layers sits on the first.
- **Numbers:** 9 segments, 40 degrees apart; upper plate offset 20 LDU; plate centres about 66 LDU from the ring centre. About 9 x 9 studs; four plate layers in the model.
- **Key parts:** 4032a 2 x 2 round plate, the only part
- **Mount:** Top studs and bottom undersides are free, off the square grid; it lies flat.
- **Adapt:** Stack more layer pairs for a tower. Keep the 40 degree pitch and one stud step for this diameter.
- **Care:** Joints between some neighbouring segments are off grid and only approximate. Three layers (27 plates) are the least that closes; the model has four.

## Place it

```json
"assets": ["../../examples/techniques/0056-round-plate-ring/model.mpd"]

{"id": "round-plate-ring", "ref": "0056.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [20, 8, -40]}}
```

Its colours: 25 Orange, 4 Red, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0056.ldr` | result | Ring of nine stepped round-plate stacks, four plates high. | `"on": {"socket_at": [20, 8, -40]}`; 4 undersides fit a host; keep X -70 to 109, Z -10 to 166 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0056](https://brick.camp/entry/plate-2x2-round-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0056",
 "title": "Nine-sided ring from 2 x 2 round plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "organic round ring using only round plates. Each segment is two 2 x 2 round plates, the upper one shifted one stud on the lower so that they share two studs. Segments repeat every 40 degrees around a circle, neighbours overlapping at different heights, and a second pair of layers sits on the first.",
 "aliases": ["technique:0056"],
 "families": ["technique", "rings"],
 "subjects": ["round tower from round plates", "old stone tower", "ruined turret", "flower ring", "organic circle", "bumpy round wall", "nine sided ring", "well or chimney rim", "hollow tree trunk"],
 "techniques": ["polygon 9", "circle"],
 "key_parts": ["4032a"],
 "section": "0056.ldr",
 "model": "examples/techniques/0056-round-plate-ring/model.mpd",
 "model_sha256": "87d8bd1e8dbed955ce1573cdf23a3f780dc0d5abcbb02aad274a3233012b81ad",
 "parts_digest": "2f3eeff86e4eebde",
 "preview": "examples/techniques/0056-round-plate-ring/image.png",
 "source": "https://brick.camp/entry/plate-2x2-round-ring/"
}]
```
