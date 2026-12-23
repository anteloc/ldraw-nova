# 10-sided ring from hinge plates

![10-sided ring from hinge plates](image.png)

- **Need:** a small closed ring or wheel about 5 studs across
- **How it works:** Each unit is a 1 x 2 hinge base and a 2 x 2 hinge top swung to an angle. The top's studs plug into the underside of the next unit's base, and ten units turning 36 degrees each close into a circle.
- **Numbers:** 10 units, 36 degrees each; 20 parts per ring; about 5 x 5 studs, 2 studs (40 LDU) wide.
- **Key parts:** 3937 1 x 2 hinge base, takes the neighbouring top's studs underneath; 6134 2 x 2 hinge top, swings to set the angle and plugs into the next base; 6141 clear round plate at the ring centre, shown only as a marker
- **Mount:** No stud face is left free for the next part in an obvious way; the ring axis is horizontal as modelled, like a wheel.
- **Adapt:** The unit and its 36 degree hinge setting must stay for this 10-sided ring.
- **Care:** The centre of the ring is crossed by the thin edges of the units; check clearance if adding an axle.

## Place it

```json
"assets": ["../../examples/techniques/0046-hinge-top-base-ring/model.mpd"]

{"id": "hinge-top-base-ring", "ref": "0046 - hinge-top-base-ring.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0046 - hinge-top-base-ring.ldr` | result | Closed ring of ten hinge units, seen along its axis. | see Mount: no free stud or underside that a host can reach |
| `6141.dat` | aid | Clear round plate at the centre of the first ring. | a part: `part 6141` lists its studs and undersides |
| `0046 - hinge-ring-segment.ldr` | segment | One hinge base and top unit shown alone. | `"on": {"socket_at": [24.835, 112, 33.541], "roll": 45.0}`; 2 undersides fit a host; other parts reach 8.6 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |
| `0046 - hinge-top-base-ring-turned.ldr` | other view | The same ring turned 45 degrees about the vertical. | – |
| `6141.dat` | aid | Clear round plate at the centre of the turned ring. | a part: `part 6141` lists its studs and undersides |

Source: [brick.camp 0046](https://brick.camp/entry/hinge-topbase-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0046",
 "title": "10-sided ring from hinge plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small closed ring or wheel about 5 studs across. Each unit is a 1 x 2 hinge base and a 2 x 2 hinge top swung to an angle. The top's studs plug into the underside of the next unit's base, and ten units turning 36 degrees each close into a circle.",
 "aliases": ["technique:0046"],
 "families": ["technique", "rings"],
 "subjects": ["small round ring", "wheel from hinges", "circular window", "decagon", "round porthole", "turbine or engine ring", "gear-like circle", "36 degree hinge"],
 "techniques": ["polygon 10", "circle"],
 "key_parts": ["3937", "6134", "6141"],
 "section": "0046 - hinge-top-base-ring.ldr",
 "model": "examples/techniques/0046-hinge-top-base-ring/model.mpd",
 "model_sha256": "5b3561810a3e6249429fbc9a28a94533c70afefa30d51d5b36383bd70127a7dc",
 "parts_digest": "974d65cf2e02ea74",
 "preview": "examples/techniques/0046-hinge-top-base-ring/image.png",
 "source": "https://brick.camp/entry/hinge-topbase-ring/"
}]
```
