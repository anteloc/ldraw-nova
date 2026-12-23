# Ten-sided ring from hinge plates and clips

![Ten-sided ring from hinge plates and clips](image.png)

- **Need:** a near-round ring or drum with flat tiles facing outwards
- **How it works:** Stacked 1 x 4 hinge plates make a closed ten-link chain, alternating between two plate levels, and each side hangs a bracket on it. On each bracket's upright face are a 1 x 1 clip and a 1 x 1 handle plate, and each clip grips the neighbouring side's handle bar to close the corner.
- **Numbers:** 10 sides, 36 degrees turn at each corner; hinge pivots 40 LDU apart on a radius of about 64.5; outer faces about 93.6 from the centre, about 187 across the flats; two hinge plate layers, 5 parts per side.
- **Key parts:** 99780 bracket that sits under the hinge plates and turns studs outward; 2429 hinge plate half that sets the pivot spacing; 2430 matching hinge half, on the next side; 26047 outward facing plate with a bar for the next corner; 6019 outward facing clip that grips the neighbour's bar
- **Mount:** Ring axis is vertical; hinge plate studs face up and can carry a layer at matching positions, and each side's outward clip and handle plates face sideways.
- **Adapt:** Change the number of sides by adding or removing 5-part sides; the turn per corner is 360 divided by the sides. Use an even count so the two hinge levels alternate, and keep the 40 LDU pivot spacing.
- **Care:** The white plate is not attached to the ring. Hinges are free to turn, so the ring keeps its shape only when closed and fixed to something.

## Place it

```json
"assets": ["../../examples/techniques/0193-decagon-ring/model.mpd"]

{"id": "decagon-ring", "ref": "0193 - decagon-ring.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 16, 0]}}
```

Its colours: 25 Orange, 7 Light_Grey, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `3034.dat` | aid | White 2 x 8 plate lying loose under the ring. | a part: `part 3034` lists its studs and undersides |
| `0193 - decagon-ring.ldr` | result | Closed ten-sided ring of hinges, brackets, clips and handles. | `"on": {"socket_at": [-10, 16, 0]}`; 2 undersides fit a host; keep X -95 to 116, Z -29 to 173 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0193](https://brick.camp/entry/clip-handle-swivel-decagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0193",
 "title": "Ten-sided ring from hinge plates and clips",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a near-round ring or drum with flat tiles facing outwards. Stacked 1 x 4 hinge plates make a closed ten-link chain, alternating between two plate levels, and each side hangs a bracket on it. On each bracket's upright face are a 1 x 1 clip and a 1 x 1 handle plate, and each clip grips the neighbouring side's handle bar to close the corner.",
 "aliases": ["technique:0193"],
 "families": ["technique", "rings"],
 "subjects": ["ten sided circle", "decagon", "round tower wall", "wheel rim", "circular window frame", "porthole", "drum or barrel shape", "36 degree angle"],
 "techniques": ["polygon 10", "circle"],
 "key_parts": ["2429", "2430", "26047", "6019", "99780"],
 "section": "0193 - decagon-ring.ldr",
 "model": "examples/techniques/0193-decagon-ring/model.mpd",
 "model_sha256": "e1aaf7306f5ed643cfbe59de7f9ccc136b5a515e8a09d4dc67a1088388fac1d7",
 "parts_digest": "e041d204c45831f7",
 "preview": "examples/techniques/0193-decagon-ring/image.png",
 "source": "https://brick.camp/entry/clip-handle-swivel-decagon/"
}]
```
