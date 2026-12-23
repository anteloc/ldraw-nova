# Round pin tiles plugged into Technic brick ends

![Round pin tiles plugged into Technic brick ends](image.png)

- **Need:** round discs or connection points on two opposite faces of one brick
- **How it works:** Each round 1 x 1 tile with a pin pushes its pin into the axle hole of a 1 x 1 Technic brick, one from each end. The disc rests against the brick face with its open recess facing outward, while the brick's own stud still points up.
- **Numbers:** Two tiles 180 degrees apart, both 90 degrees from the brick's stud. Each disc adds 8 LDU, 36 LDU overall depth, 20 LDU wide. Disc top level with the brick top, bottom 4 LDU above the brick's base.
- **Key parts:** 73230 1 x 1 Technic brick with axle hole through it; 20482 round 1 x 1 tile with a pin and a hole, the outward facing disc
- **Mount:** The brick sits on studs and keeps its top stud free. The outer recess of each disc faces sideways and may take a bar or stud.
- **Adapt:** Fit a tile on one end only, change colours, or use the pair as lamps, wheels or jet nozzles.
- **Care:** The pins are pushed into a cross shaped hole, not a round one.

## Place it

```json
"assets": ["../../examples/techniques/0232-bar-tiles-in-axlehole/model.mpd"]

{"id": "bar-tiles-in-axlehole", "ref": "0232 - brick-with-two-discs.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [10, -14, -8], "socket_axis": "-Z"}}
```

Its colours: 10 Bright_Green, 71 Light_Bluish_Grey. Add `"recolour": {"10": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0232 - brick-with-two-discs.ldr` | result | Technic brick with a round pin tile plugged into each end of its hole. | `"on": {"socket_at": [10, -14, -8], "socket_axis": "-Z"}`; 1 underside fits a host |
| `20482.dat` | aid | One tile shown on its own so its pin can be seen. | a part: `part 20482` lists its studs and undersides |

Source: [brick.camp 0232](https://brick.camp/entry/tiles-1x1-with-bar-in-axle-hole/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0232",
 "title": "Round pin tiles plugged into Technic brick ends",
 "kind": "technique",
 "scope": "construction",
 "lesson": "round discs or connection points on two opposite faces of one brick. Each round 1 x 1 tile with a pin pushes its pin into the axle hole of a 1 x 1 Technic brick, one from each end. The disc rests against the brick face with its open recess facing outward, while the brick's own stud still points up.",
 "aliases": ["technique:0232"],
 "families": ["technique", "directions"],
 "subjects": ["headlights front and back", "round detail on the side of a brick", "small wheels on a brick", "lamp or lens facing sideways", "jet nozzle on a 1 x 1", "tile attached to brick side", "two-sided SNOT"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["20482", "73230"],
 "section": "0232 - brick-with-two-discs.ldr",
 "model": "examples/techniques/0232-bar-tiles-in-axlehole/model.mpd",
 "model_sha256": "43773e7ec2e0f3f2269a249c43412122d00db9258862d218f66b855ce0e5230d",
 "parts_digest": "e55a082038d4dc30",
 "preview": "examples/techniques/0232-bar-tiles-in-axlehole/image.png",
 "source": "https://brick.camp/entry/tiles-1x1-with-bar-in-axle-hole/"
}]
```
