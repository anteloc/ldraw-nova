# Faceted donut of cheese slopes on rocker hinges

![Faceted donut of cheese slopes on rocker hinges](image.png)

- **Need:** a small round torus or wreath with a smooth faceted surface
- **How it works:** A chain alternates 1 x 2 hinge base and 2 x 2 rocker hinge top: the next base sits on two studs of the top and a cheese slope on the other two. Each hinge tilts about 33 degrees and the chain closes into a ring.
- **Numbers:** 16 hinge pairs and 16 cheese slopes (48 parts); 8 repeats of 6 parts turned 45 degrees each; hinge tilt 32 to 33 degrees; author's size 19 x 19 plates (152 LDU) by 3 studs (60 LDU); octagonal ring.
- **Key parts:** 3937 hinge base, stacked on the previous top; 6134 2 x 2 hinge top that gives the tilt and carries the next pieces; 85984 cheese slope facing the ring's surface
- **Mount:** The ring closes on itself and shows almost no free studs; stand or hang it, or replace a cheese slope with a connecting part. It is flat like a wheel.
- **Adapt:** Build in 6-part units; eight of them close the ring at 45 degrees each. Recolour slopes and hinges freely; changing the count means changing the hinge angles.
- **Care:** Ring relies on every hinge being set to the same tilt, about 33 degrees.

## Place it

```json
"assets": ["../../examples/techniques/0088-hinge-cheese-donut/model.mpd"]

{"id": "hinge-cheese-donut", "ref": "0088 - hinge-cheese-donut.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 4 Red, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0088 - hinge-cheese-donut.ldr` | result | Closed donut of 16 tilted hinge pairs, each with a cheese slope. | see Mount: no free stud or underside that a host can reach |
| `0088 - donut-half-unit-low.ldr` | segment | Hinge pair with cheese slope, one half of the repeated unit. | `"on": {"socket_at": [150, 45.81, 107.747], "socket_axis": [0.0, 0.83867, 0.544639]}`; 2 undersides fit a host; other parts reach 7.3 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |
| `0088 - donut-half-unit-high.ldr` | segment | Hinge pair with cheese slope turned the other way, second half of unit. | `"on": {"socket_at": [130, -32, 100]}`; 2 undersides fit a host; other parts reach 7 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |

Source: [brick.camp 0088](https://brick.camp/entry/hinge-topbase-cheese-donut/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0088",
 "title": "Faceted donut of cheese slopes on rocker hinges",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small round torus or wreath with a smooth faceted surface. A chain alternates 1 x 2 hinge base and 2 x 2 rocker hinge top: the next base sits on two studs of the top and a cheese slope on the other two. Each hinge tilts about 33 degrees and the chain closes into a ring.",
 "aliases": ["technique:0088"],
 "families": ["technique", "rings"],
 "subjects": ["donut shape", "torus ring", "wreath or lifebuoy", "round tyre with slopes", "twisted ring from hinges", "small circular portal", "octagon ring smooth sides", "engine nozzle ring"],
 "techniques": ["polygon 8", "toroid"],
 "key_parts": ["3937", "6134", "85984"],
 "section": "0088 - hinge-cheese-donut.ldr",
 "model": "examples/techniques/0088-hinge-cheese-donut/model.mpd",
 "model_sha256": "82a527fac256e47b0f0755d373222cbf31e20dadc23c751fdaeb34bc72c170ac",
 "parts_digest": "034c86ba86a5abcc",
 "preview": "examples/techniques/0088-hinge-cheese-donut/image.png",
 "source": "https://brick.camp/entry/hinge-topbase-cheese-donut/"
}]
```
