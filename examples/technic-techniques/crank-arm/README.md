# Turn an arm about one pin

![Turn an arm about one pin](image.png)

- **Need:** a door, boom, lever or pedal that swings about one point.
- **Used for:** doors, crane booms, brake pedals, the hands of a clock.
- **Choose it when:** the load may swing on an arc and may tilt with the arm.
- **Leave it when:** the load must stay level (`technique-parallelogram-linkage`) or move in a straight line (any other linkage of this family)
- **How it works:** A frictionless pin joins the end holes of two beams. It is the only joint, so the arm has one motion: it turns.
- **Numbers:** The arm is 4 studs from pivot to output (5 holes) and turns all the way round, one layer above the frame.
- **Key parts:** 3673 the frictionless pivot; a friction pin (2780) would hold the arm still.
- **Adapt:** Use any beam length. For a door or boom that must keep its pose, make the pivot a friction pin and leave out the `mechanism`.

## Build it

Copy this section into your plan and change the colours:

```json
{"name": "crank-arm.ldr",
 "description": "One arm on one frictionless pin; the pin at its free end carries the load.",
 "mechanism": {"ground": "frame", "input": "arm"},
 "steps": [[
  {"id": "frame", "ref": "32278.dat", "colour": 4, "at": [0, 0, 0]},
  {"id": "arm", "ref": "32316.dat", "colour": 15, "join": {"to": "frame", "holes": {"hole-14": "hole-4"}, "side": "-Y", "roll": 180, "pins": "3673.dat"}},
  {"id": "output", "ref": "3673.dat", "colour": 71, "on": {"to": "arm", "hole": "hole-0", "pin": "grip-0", "side": "-Y"}}]]}
```

It lies flat with the frame at the bottom. This stands it on the front of `BEAM`, a beam or Technic brick along X with 13 holes or more:

```json
{"id": "crank-arm", "ref": "crank-arm.ldr", "colour": 16, "join": {"to": "BEAM", "holes": {"hole-0": "frame/hole-12", "hole-12": "frame/hole-0"}, "side": "-Z", "flip": true}}
```

It then points up; swap the two `frame/` holes to make it hang down. Your own beam can replace the frame: start the joins at its holes. The pins turn freely: what holds the pose is the model around it, such as the load, a motor or a second support.

The free end of the pin `output` carries your load. Put any part with a pin hole there:

```json
{"id": "load", "ref": "18654.dat", "colour": 25, "on": {"to": "output", "hole": "hole-0", "pin": "grip-1"}}
```

## Poses

The `roll` of each bar, in degrees. Every pose is checked for clashes; use one column as a whole.

| Bar | as drawn | start | middle | end |
|---|---|---|---|---|
| `arm` | 180 | 30 | 90 | 150 |
| output at X, Z | 0, 220 | 40, 71 | 80, 140 | 40, 209 |

Source: [lego-linkages](https://github.com/kovzol/lego-linkages) by Zoltán Kovács, [GPL-3.0](../LICENSE). Friction pins were replaced by frictionless ones so that the joints turn; bars were named and described here.

```ldraw-knowledge
[{
 "id": "technique-crank-arm",
 "title": "Turn an arm about one pin",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a door, boom, lever or pedal that swings about one point. A frictionless pin joins the end holes of two beams. It is the only joint, so the arm has one motion: it turns.",
 "aliases": ["technique:crank-arm"],
 "families": ["technique", "technic", "linkages"],
 "subjects": ["swing arm", "boom pivot", "lever", "pedal", "door that turns on a pin", "compass", "rotating arm", "circular path"],
 "techniques": ["linkage"],
 "key_parts": ["3673"],
 "section": "crank-arm.ldr",
 "model": "examples/technic-techniques/crank-arm/model.mpd",
 "model_sha256": "d1ec23728777a63178a299ca09a3eeb0a3bebdf6979dbadcabf55460de4a9ad6",
 "parts_digest": "0481300fb6b49dca",
 "plan": "examples/technic-techniques/crank-arm/plan.json",
 "preview": "examples/technic-techniques/crank-arm/image.png",
 "source": "https://github.com/kovzol/lego-linkages"
}]
```
