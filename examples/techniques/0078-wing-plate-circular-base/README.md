# Huge flat ring of 19 wing plates on hinges

![Huge flat ring of 19 wing plates on hinges](image.png)

- **Need:** A large round flat base or ring with a central hole
- **How it works:** Each segment is a left and a right 3 x 12 wing plate; 2 x 4 plates and pairs of hinge plates on top tie neighbouring wings together. Every hinge is set to the same bend, so 19 segments close into a circle.
- **Numbers:** 19 sides, about 18.95 degrees per segment (360/19). Overall 37 x 37 studs (740), 2 plates high. Seven parts per segment, 133 in all. From the ring centre the inner hinge plates have origins at radius 121, the 2 x 4 plates at 200 and the outer hinge plates at 242.
- **Key parts:** 47397 left 3 x 12 wing forming the ring surface; 47398 right 3 x 12 wing forming the ring surface; 2429 hinge plate base of the inner and outer chains; 2430 hinge plate top that sets the bend between segments; 3020 2 x 4 plate bridging wings mid-ring
- **Mount:** Lies flat, studs up. Open studs on the wings take scenery, walls or tiles; the underside can rest on a baseplate or studs below.
- **Adapt:** Repeat the seven-part segment; keep 19 segments and about 19 degrees of hinge bend for this wing shape. Stack walls or a rim on the free studs.

## Place it

```json
"assets": ["../../examples/techniques/0078-wing-plate-circular-base/model.mpd"]

{"id": "wing-plate-circular-base", "ref": "0078 - wing-plate-circular-base.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-330.974, 8, -219.341], "roll": 4.0}}
```

Its colours: 4 Red, 14 Yellow, 25 Orange. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0078 - wing-plate-circular-base.ldr` | result | Complete ring of 19 segments with inner and outer hinge chains. | `"on": {"socket_at": [-330.974, 8, -219.341], "roll": 4.0}`; 44 undersides fit a host; keep X -91 to 635, Z -375 to 355 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0078 - wing-plate-circular-base-segment.ldr` | segment | One segment shown tilted up in the middle of the ring. | `"on": {"socket_at": [-63.556, -118.546, -232.329], "socket_axis": [-0.612372, 0.5, 0.612372], "roll": 35.0}`; 22 undersides fit a host; keep X -48 to 88, Z -91 to 157 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0078](https://brick.camp/entry/wing-3x12-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0078",
 "title": "Huge flat ring of 19 wing plates on hinges",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A large round flat base or ring with a central hole. Each segment is a left and a right 3 x 12 wing plate; 2 x 4 plates and pairs of hinge plates on top tie neighbouring wings together. Every hinge is set to the same bend, so 19 segments close into a circle.",
 "aliases": ["technique:0078"],
 "families": ["technique", "rings"],
 "subjects": ["large circle base", "round platform", "fountain basin", "circular floor", "big flat ring", "arena or plaza", "space station deck", "19 sided polygon"],
 "techniques": ["polygon 19", "circle"],
 "key_parts": ["2429", "2430", "3020", "47397", "47398"],
 "section": "0078 - wing-plate-circular-base.ldr",
 "model": "examples/techniques/0078-wing-plate-circular-base/model.mpd",
 "model_sha256": "f4322a3e862b751f5ba7b0a561228e821b6c4b8bbc6dd9973f723c2c98887028",
 "parts_digest": "93508d9da25951af",
 "preview": "examples/techniques/0078-wing-plate-circular-base/image.png",
 "source": "https://brick.camp/entry/wing-3x12-ring/"
}]
```
