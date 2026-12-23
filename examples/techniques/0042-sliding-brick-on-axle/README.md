# Technic brick slides along an axle between two ends

![Technic brick slides along an axle between two ends](image.png)

- **Need:** a brick that slides and turns on a rail
- **How it works:** Two 1 x 2 Technic bricks with axle holes are fixed near the ends of a 6-long axle. A 1 x 1 Technic brick with a round hole sits on the axle between them, so it can slide and rotate freely and can be set at any position off the stud grid.
- **Numbers:** Axle 6 long (120 LDU); end bricks centred 100 LDU apart; clear gap 80 LDU; slider is 20 LDU deep, so travel is 60 LDU (30 each side of centre); overall 6 studs along the axle, 2 studs wide, 1 brick high.
- **Key parts:** 3706 6-long axle, the rail; 32064a 1 x 2 brick with axle hole, fixed end stop that holds the axle; 6541 1 x 1 brick with round hole, the slider
- **Mount:** Studs and undersides of both end bricks are free, studs up; the slider's top stud is free to carry something.
- **Adapt:** Use a longer axle for more travel: travel equals the gap between end bricks minus 20 LDU. More sliders can share the axle.
- **Care:** The slider also rotates on the axle; a single axle does not keep it upright.

## Place it

```json
"assets": ["../../examples/techniques/0042-sliding-brick-on-axle/model.mpd"]

{"id": "sliding-brick-on-axle", "ref": "0042.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [10, 22, 50]}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0042.ldr` | result | Axle held by two end bricks with a sliding 1 x 1 brick between. | `"on": {"socket_at": [10, 22, 50]}`; 4 undersides fit a host; keep X -30 to 10, Z -110 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0042](https://brick.camp/entry/technic-brick-on-axle-sliding/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0042",
 "title": "Technic brick slides along an axle between two ends",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a brick that slides and turns on a rail. Two 1 x 2 Technic bricks with axle holes are fixed near the ends of a 6-long axle. A 1 x 1 Technic brick with a round hole sits on the axle between them, so it can slide and rotate freely and can be set at any position off the stud grid.",
 "aliases": ["technique:0042"],
 "families": ["technique", "mechanisms"],
 "subjects": ["sliding block on a rail", "adjustable position brick", "sliding door mechanism", "moving carriage on a track", "offset a brick by any distance", "rotating brick on an axle", "linear slider"],
 "techniques": ["stud shift"],
 "key_parts": ["32064a", "3706", "6541"],
 "section": "0042.ldr",
 "model": "examples/techniques/0042-sliding-brick-on-axle/model.mpd",
 "model_sha256": "bc75e90c70a037ab3a678307580a6e8d8b076f11820b7a0d5216340ab42b78fb",
 "parts_digest": "c08ecdbdd977c408",
 "preview": "examples/techniques/0042-sliding-brick-on-axle/image.png",
 "source": "https://brick.camp/entry/technic-brick-on-axle-sliding/"
}]
```
