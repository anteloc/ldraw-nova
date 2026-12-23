# Rigid pentagon from swivel hinge plates

![Rigid pentagon from swivel hinge plates](image.png)

- **Need:** A regular pentagon with exact 72 degree turns from hinge plates
- **How it works:** Each side carries the two halves of a 1x4 swivel hinge plate pointing out from its ends, with a finger hinge plate spanning both. The half on one side pins into the half on the next, so five sides close into a loop whose turn angle can only be 72 degrees.
- **Numbers:** 5 sides, turn 72 degrees (inside angle 108); hinge pivots form a pentagon with 40 LDU sides, about 27.5 LDU from centre to side; about 140 LDU across; 16 LDU (2 plates) tall plus studs.
- **Key parts:** 2429 swivel hinge base half, lower layer; 2430 swivel hinge top half, pins with the neighbour's base; 60471 locking hinge plate with two fingers pointing to the centre, ties the two halves; 3023b outer plate also tying the two halves
- **Mount:** A flat ring, studs up: the two studs on each inner plate and each outer plate are free, with the hinge undersides below. The dual fingers point into the central opening.
- **Adapt:** For other regular polygons change the side count and turn each side by 360 divided by the count; lengthen sides while each pivot stays shared by two sides.
- **Care:** Until all five corners are closed the hinges swing freely.

## Place it

```json
"assets": ["../../examples/techniques/0243-hinged-pentagon/model.mpd"]

{"id": "hinged-pentagon", "ref": "0243.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10.003, 0, 57.6]}}
```

Its colours: 14 Yellow, 7 Light_Grey, 0 Black. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0243.ldr` | result | Five hinged sides closed into a flat regular pentagon ring. | `"on": {"socket_at": [-10.003, 0, 57.6]}`; 4 undersides fit a host; keep X -63 to 83, Z -129 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0243 - segment.ldr` | segment | One side: two swivel hinge halves with a finger plate and a plain plate. | `"on": {"socket_at": [-10, 0, 28]}`; 4 undersides fit a host; keep X -18 to 38, Z -38 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0243](https://brick.camp/entry/hinged-locking-2-fingers-pentagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0243",
 "title": "Rigid pentagon from swivel hinge plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A regular pentagon with exact 72 degree turns from hinge plates. Each side carries the two halves of a 1x4 swivel hinge plate pointing out from its ends, with a finger hinge plate spanning both. The half on one side pins into the half on the next, so five sides close into a loop whose turn angle can only be 72 degrees.",
 "aliases": ["technique:0243"],
 "families": ["technique", "rings"],
 "subjects": ["pentagon shape", "five sided ring", "72 degree angle", "regular polygon with hinges", "base for a five pointed star", "five sided tower floor", "pentagonal frame"],
 "techniques": ["stud turn 72", "polygon 5"],
 "key_parts": ["2429", "2430", "3023b", "60471"],
 "section": "0243.ldr",
 "model": "examples/techniques/0243-hinged-pentagon/model.mpd",
 "model_sha256": "9da5492c9cbcfabb5a816f6a2a306973155e4ed8abf255131e315d2ca704110a",
 "parts_digest": "0503e8c97f2187fe",
 "preview": "examples/techniques/0243-hinged-pentagon/image.png",
 "source": "https://brick.camp/entry/hinged-locking-2-fingers-pentagon/"
}]
```
