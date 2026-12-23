# Frame with studs up and down from hinge tops

![Frame with studs up and down from hinge tops](image.png)

- **Need:** a thin open frame with studs on both top and bottom
- **How it works:** Four 1x2 hinge tops form a rectangle: the pins of the top and bottom pieces plug into the hollow studs of the two side pieces, which face inward. The top keeps its studs up and the bottom keeps its studs down.
- **Numbers:** Studs tilted 180 degrees (outer studs up and down). Side pieces 40 LDU apart; frame 80 wide with the outer pins, 40 high, 20 deep (4 x 1 x 2 studs). 4 parts.
- **Key parts:** 3938 all four sides; its end pins fit the hollow studs of another hinge top
- **Mount:** Top and bottom each give two hollow studs, facing up and down. The side pieces stick out with their own pins, pointing up and down.
- **Adapt:** Only the four hinge tops are needed; keep the side pieces 40 LDU apart so the pins reach their studs.

## Place it

```json
"assets": ["../../examples/techniques/0019-hinge-top-frame/model.mpd"]

{"id": "hinge-top-frame", "ref": "0019 - hinge-top-frame.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-49, -20, 46]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0019 - hinge-top-frame.ldr` | result | Closed rectangular frame of four hinge tops. | `"under": {"stud_at": [-49, -20, 46]}`; 2 studs fit a host |
| `0019 - frame-exploded.ldr` | exploded view | Side pieces pulled away to show the pins entering the studs. | – |

Source: [brick.camp 0019](https://brick.camp/entry/hinge-top-frame/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0019",
 "title": "Frame with studs up and down from hinge tops",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a thin open frame with studs on both top and bottom. Four 1x2 hinge tops form a rectangle: the pins of the top and bottom pieces plug into the hollow studs of the two side pieces, which face inward. The top keeps its studs up and the bottom keeps its studs down.",
 "aliases": ["technique:0019"],
 "families": ["technique", "directions"],
 "subjects": ["studs up and down in a thin frame", "DSNOT Didier", "reverse studs without bracket", "hinge top trick", "small window frame", "open rectangular truss", "double sided mount one stud deep"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3938"],
 "section": "0019 - hinge-top-frame.ldr",
 "model": "examples/techniques/0019-hinge-top-frame/model.mpd",
 "model_sha256": "7124664cb8d6403cf58b11f2c6cf54d82043616a4ed776d39eacd0c6167ed0ff",
 "parts_digest": "6fe4c005886aca1e",
 "preview": "examples/techniques/0019-hinge-top-frame/image.png",
 "source": "https://brick.camp/entry/hinge-top-frame/"
}]
```
