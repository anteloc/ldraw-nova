# Hinged plate faces make a hollow cube

![Hinged plate faces make a hollow cube](image.png)

- **Need:** a hollow polyhedron whose faces clip together at any angle
- **How it works:** Each face is a square frame of four 1 x 6 plates on swivel hinge plates, with handle plates on two opposite edges and clip plates on the other two. Neighbouring faces clip bar into clip, and the clip joint swings to the angle the solid needs.
- **Numbers:** Cube of 6 faces and 12 edges, about 200 LDU (10 studs) across; faces at 90 degrees; 16 parts per face, 96 in all.
- **Key parts:** 48336 1 x 2 plate with handle, the bar half of an edge joint; 60470b 1 x 2 plate with clips, the other half; 3666 1 x 6 plate, one side of a face; 2429 hinge plate base at one end of each side; 2430 hinge plate top at the other end, pivoting at the corner
- **Mount:** Every face has studs facing outward along its edges, so tiles, plates or panels can be added on all six sides.
- **Adapt:** Make triangles or pentagons from 3 or 5 edge strips and set the clip joints to the angle between faces, giving other polyhedra. Change the plate length equally on all edges.
- **Care:** Faces are open frames with notched corners. The corner hinges let a lone face skew until it is clipped to its neighbours.

## Place it

```json
"assets": ["../../examples/techniques/0258-hinged-plate-cube/model.mpd"]

{"id": "hinged-plate-cube", "ref": "0258.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [70.318, -100.281, 9.992]}}
```

Its colours: 19 Tan, 10 Bright_Green, 25 Orange, 14 Yellow. Add `"recolour": {"19": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0258.ldr` | result | Six open square faces clipped together into a cube. | `"under": {"stud_at": [70.318, -100.281, 9.992]}`; 24 studs fit a host |
| `0258 - face.ldr` | segment | One square face: four edge strips pivoted together at the corners. | `"under": {"stud_at": [69.985, -17.448, 9.985]}`; 24 studs fit a host |
| `0258 - edge-with-bar.ldr` | segment | Edge strip with a handle plate in the middle. | `"on": {"socket_at": [10, 0, -4]}`; 6 undersides fit a host; keep X -78 to 58, Z -18 to 26 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0258 - edge-with-clips.ldr` | segment | Edge strip with a clip plate in the middle. | `"under": {"stud_at": [10, -17.448, 3.015]}`; 6 studs fit a host |

Source: [brick.camp 0258](https://brick.camp/entry/platonic-solids-via-hinged-plates/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0258",
 "title": "Hinged plate faces make a hollow cube",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a hollow polyhedron whose faces clip together at any angle. Each face is a square frame of four 1 x 6 plates on swivel hinge plates, with handle plates on two opposite edges and clip plates on the other two. Neighbouring faces clip bar into clip, and the clip joint swings to the angle the solid needs.",
 "aliases": ["technique:0258"],
 "families": ["technique", "solids"],
 "subjects": ["cube frame", "hollow box", "dice shape", "platonic solid", "polyhedron", "dodecahedron or icosahedron method", "geodesic dome faces", "ball of hinged panels"],
 "techniques": ["stud tilt 90", "stud tilt 180", "polyhedron 6"],
 "key_parts": ["2429", "2430", "3666", "48336", "60470b"],
 "section": "0258.ldr",
 "model": "examples/techniques/0258-hinged-plate-cube/model.mpd",
 "model_sha256": "19e7862b2ea207f37efc6b12f03cbdb62cea307bdabc51173ec64e900a96713a",
 "parts_digest": "975f9baa04e2c42b",
 "preview": "examples/techniques/0258-hinged-plate-cube/image.png",
 "source": "https://brick.camp/entry/platonic-solids-via-hinged-plates/"
}]
```
