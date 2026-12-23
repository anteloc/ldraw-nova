# Regular hexagon from ball and socket plates

![Regular hexagon from ball and socket plates](image.png)

- **Need:** a small regular hexagon frame with studs facing outward
- **How it works:** Six 1 x 2 plates with a ball at one end and a socket at the other are chained into a closed loop, each turned 60 degrees. Two opposite sides are fixed to side-stud plates in the middle through a spacer plate, which holds the hexagon regular.
- **Numbers:** 6 sides, 60 degrees apart; each side plate's stud face 56 LDU from the centre, 112 LDU between opposite sides; about 6 x 7 studs, 1 stud tall.
- **Key parts:** 14419 the six sides, joined ball into socket; 99206 central plates whose side studs hold two opposite sides; 3023b spacer plates between the centre and the two braced sides
- **Mount:** The studs of all six sides face outward horizontally; those of the two braced sides are on the outside too. The central plates' studs face up.
- **Adapt:** Stack rings, or make longer sides with other ball and socket parts; keep 60 degrees at each joint and match the spine to the distance between opposite sides.
- **Care:** The corners are ball joints; without the spine the ring can deform.

## Place it

```json
"assets": ["../../examples/techniques/0220-towball-socket-hexagon/model.mpd"]

{"id": "towball-socket-hexagon", "ref": "0220.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 11.6, -10]}}
```

Its colours: 72 Dark_Bluish_Grey, 71 Light_Bluish_Grey, 14 Yellow. Add `"recolour": {"72": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0220.ldr` | result | Closed hexagon of six ball and socket plates braced by a central spine. | `"on": {"socket_at": [-10, 11.6, -10]}`; 8 undersides fit a host; keep X -61 to 81, Z -53 to 73 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0220](https://brick.camp/entry/plate-1x2-towball-socket-hexagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0220",
 "title": "Regular hexagon from ball and socket plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small regular hexagon frame with studs facing outward. Six 1 x 2 plates with a ball at one end and a socket at the other are chained into a closed loop, each turned 60 degrees. Two opposite sides are fixed to side-stud plates in the middle through a spacer plate, which holds the hexagon regular.",
 "aliases": ["technique:0220"],
 "families": ["technique", "rings"],
 "subjects": ["hexagon frame", "six sided ring", "spaceship hull cross section", "60 degree angles", "polygon structure for a large ship", "hexagonal tower core", "ball joint polygon", "studs facing six directions"],
 "techniques": ["stud tilt 60", "polygon 6"],
 "key_parts": ["14419", "3023b", "99206"],
 "section": "0220.ldr",
 "model": "examples/techniques/0220-towball-socket-hexagon/model.mpd",
 "model_sha256": "ba9d95dcd6fd5fa68e4fc77d89b5ca3bb3898ede87e6bc64868ce1e9b141b904",
 "parts_digest": "0f884bc69adbba74",
 "preview": "examples/techniques/0220-towball-socket-hexagon/image.png",
 "source": "https://brick.camp/entry/plate-1x2-towball-socket-hexagon/"
}]
```
