# Studded wheel from handle plates between two large dishes

![Studded wheel from handle plates between two large dishes](image.png)

- **Need:** a large round wheel with a ribbed, knobbly tread
- **How it works:** 44 plates 1 x 2 with handle stand face to face in a circle, handles outward, long sides along the axle, each with its studs in the underside of the next. Two 8 x 8 dishes on 2 x 2 round bricks and an axle close over the ring from both sides and trap it.
- **Numbers:** 44 plates turned 8.18 degrees each; plate origins on a radius of about 65 LDU; dishes 8 studs (160 LDU) across; dish stud faces 78 LDU apart; author's size 23 x 23 plates (184 LDU) by 5 studs; 49 parts per wheel.
- **Key parts:** 2540 ring segment; its handle forms the tread; 3961 side disc that closes the wheel; 3941 joins a dish to the axle; 3705 Technic axle 4 through both halves
- **Mount:** Mount on the axle, or use the four studs in the centre of each dish's outer face. The axle is horizontal.
- **Adapt:** Change dish size only together with the plate count, since ring radius grows with the number of plates (8.18 degrees each at 44).
- **Care:** The 8.2 degree turns use the play between studs and undersides, so the checks do not recognise the joints. The dishes are not joined to the ring; they enclose it.

## Place it

```json
"assets": ["../../examples/techniques/0087-handle-plate-wheel/model.mpd"]

{"id": "handle-plate-wheel", "ref": "0087 - handle-plate-wheel.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [195.005, 53.585, 121], "stud_axis": "-Z"}}
```

Its colours: 25 Orange, 4 Red, 14 Yellow, 0 Black. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0087 - wheel-exploded.ldr` | exploded view | Ring of handle plates with both dish assemblies and axle pulled apart. | – |
| `0087 - handle-plate-wheel.ldr` | result | Assembled wheel: ring of handle plates closed by two dishes on an axle. | `"under": {"stud_at": [195.005, 53.585, 121], "stud_axis": "-Z"}`; 4 studs fit a host |

Source: [brick.camp 0087](https://brick.camp/entry/handle-ring-in-8x8-dishes/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0087",
 "title": "Studded wheel from handle plates between two large dishes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a large round wheel with a ribbed, knobbly tread. 44 plates 1 x 2 with handle stand face to face in a circle, handles outward, long sides along the axle, each with its studs in the underside of the next. Two 8 x 8 dishes on 2 x 2 round bricks and an axle close over the ring from both sides and trap it.",
 "aliases": ["technique:0087"],
 "families": ["technique", "rings"],
 "subjects": ["big round wheel", "steampunk unicycle wheel", "ribbed tyre from small plates", "gear or cog like disc", "water wheel drum", "circular ring of many plates", "paddle wheel or roller", "large circle without hinges"],
 "techniques": ["polygon 44", "circle"],
 "key_parts": ["2540", "3705", "3941", "3961"],
 "section": "0087 - handle-plate-wheel.ldr",
 "model": "examples/techniques/0087-handle-plate-wheel/model.mpd",
 "model_sha256": "ed107a66c8377b3950f3a296c75c634bef79a59e38ba6fb6d93308fdd2824fb0",
 "parts_digest": "26cee371522cd439",
 "preview": "examples/techniques/0087-handle-plate-wheel/image.png",
 "source": "https://brick.camp/entry/handle-ring-in-8x8-dishes/"
}]
```
