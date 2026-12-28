# Move a platform without tilting it (parallelogram linkage)

![Move a platform without tilting it (parallelogram linkage)](image.png)

- **Need:** a platform, bucket or tray that keeps its orientation while it moves.
- **Used for:** front loaders ([CMU](https://www.cs.cmu.edu/~rapidproto/mechanisms/chpt5.html)), parallel rulers, [steering linkages](https://en.wikipedia.org/wiki/Parallelogram_steering_linkage), and the [coupling rods](https://en.wikipedia.org/wiki/Coupling_rod) that join the wheels of a steam locomotive.
- **Choose it when:** the load must not tilt: a lift, a tray, a loader bucket, a desk lamp, a car wing; or when two parts must turn by the same angle, such as wheels.
- **Leave it when:** the load must travel in a straight line, because the platform swings on an arc.
- **How it works:** Two arms of equal length stand on a base whose pivots are as far apart as those of the platform. Opposite sides stay parallel, so the platform keeps the direction of the base.
- **Numbers:** Pivots 8 studs apart, arms 5. From 30 to 150 degrees of arm angle the platform moves 173 LDU (8.7 studs) along the base and only 50 LDU away from it. The arms are the radius of the arc.
- **Key parts:** 40490 base and platform, or the arms of the long version; 32063 two side by side make each arm: there is no full-width beam with 6 holes; 18654 one-hole spacers fill the empty layer on the long pins; 32556b long frictionless pin through three layers.
- **Adapt:** Any lengths work if both arms match and the platform matches the base. For a lift, stand the frame upright: the load then rises 8.7 studs and drifts only 2.5. Two linkages side by side carry a wide platform.
- **Care:** When the arms line up with the base, the linkage can flip into its crossed form and the platform turns over. Stop at least 15 degrees before that, or add a second pair of arms at another angle.

## Build it

Copy this section into your plan and change the colours:

```json
{"name": "parallelogram-linkage.ldr",
 "description": "A platform of 8 studs on arms of 5.",
 "mechanism": {"ground": "frame", "input": "arm-a", "outputs": ["platform", "arm-b"]},
 "steps": [[
  {"id": "frame", "ref": "32278.dat", "colour": 4, "at": [0, 0, 0]},
  {"id": "base", "ref": "40490.dat", "colour": 14, "join": {"to": "frame", "holes": {"hole-10": "hole-1", "hole-4": "hole-7"}, "side": "-Y", "pins": "3673.dat"}},
  {"id": "spacer-a", "ref": "18654.dat", "colour": 72, "join": {"to": "base", "holes": {"hole-0": "hole-0"}, "side": "-Y", "pins": false}},
  {"id": "arm-a", "ref": "32063.dat", "colour": 0, "join": {"to": "spacer-a", "holes": {"hole-0": "hole-5"}, "side": "-Y", "roll": 46.58, "pins": false}},
  {"id": "arm-a2", "ref": "32063.dat", "colour": 0, "join": {"to": "arm-a", "holes": {"hole-5": "hole-5", "hole-0": "hole-0"}, "side": "-Y", "pins": false}},
  {"id": "arm-b", "ref": "32063.dat", "colour": 0, "join": {"to": "base", "holes": {"hole-8": "hole-5"}, "side": "-Y", "roll": 46.58, "pins": false}},
  {"id": "arm-b2", "ref": "32063.dat", "colour": 0, "join": {"to": "arm-b", "holes": {"hole-5": "hole-5", "hole-0": "hole-0"}, "side": "-Y", "pins": false}},
  {"id": "spacer-b", "ref": "18654.dat", "colour": 72, "join": {"to": "arm-b2", "holes": {"hole-0": "hole-0"}, "side": "-Y", "pins": false}},
  {"id": "platform", "ref": "40490.dat", "colour": 14, "join": {"to": "arm-a2", "holes": {"hole-0": "hole-0"}, "side": "-Y", "roll": 180, "pins": false}},
  {"id": "pin-1", "ref": "32556b.dat", "colour": 71, "on": {"to": "base", "hole": "hole-0", "pin": "grip-0", "side": "-Y"}},
  {"id": "pin-2", "ref": "3673.dat", "colour": 71, "on": {"to": "base", "hole": "hole-8", "pin": "grip-0", "side": "-Y"}},
  {"id": "pin-3", "ref": "32556b.dat", "colour": 71, "on": {"to": "platform", "hole": "hole-8", "pin": "grip-0", "side": "+Y"}},
  {"id": "pin-4", "ref": "3673.dat", "colour": 71, "on": {"to": "platform", "hole": "hole-0", "pin": "grip-0", "side": "+Y"}},
  {"id": "output", "ref": "3673.dat", "colour": 71, "on": {"to": "platform", "hole": "hole-4", "pin": "grip-0", "side": "+Y"}}]]}
```

It lies flat with the frame at the bottom. This stands it on the front of `BEAM`, a beam or Technic brick along X with 15 holes or more:

```json
{"id": "parallelogram-linkage", "ref": "parallelogram-linkage.ldr", "colour": 16, "join": {"to": "BEAM", "holes": {"hole-0": "frame/hole-14", "hole-14": "frame/hole-0"}, "side": "-Z", "flip": true}}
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
| `arm-a` | 46.58 | 30 | 90 | 150 |
| `arm-b` | 46.58 | 30 | 90 | 150 |
| `platform` | 180 | 180 | 180 | 180 |
| output at X, Z | 73, -69 | 50, -87 | 100, 0 | 50, 87 |

## Other versions

Their sections are in [plan.json](plan.json), ready to copy too.

- `parallelogram-linkage - long-arms.ldr`: A platform of 4 studs on arms of 8: a longer stroke from a shorter base.

  ![parallelogram-linkage - long-arms](image-long-arms.png)

- `parallelogram-linkage - thin-rhombus.ldr`: Four thin beams of 5 studs in three thin layers: the flattest version, only a sketch, because pins hold thin beams loosely.

  ![parallelogram-linkage - thin-rhombus](image-thin-rhombus.png)

Source: [lego-linkages](https://github.com/kovzol/lego-linkages) by Zoltán Kovács, [GPL-3.0](../LICENSE). Friction pins were replaced by frictionless ones so that the joints turn; bars were named and described here.

```ldraw-knowledge
[{
 "id": "technique-parallelogram-linkage",
 "title": "Move a platform without tilting it (parallelogram linkage)",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a platform, bucket or tray that keeps its orientation while it moves. Two arms of equal length stand on a base whose pivots are as far apart as those of the platform. Opposite sides stay parallel, so the platform keeps the direction of the base.",
 "aliases": ["technique:parallelogram-linkage"],
 "families": ["technique", "technic", "linkages"],
 "subjects": ["keep a platform level", "lift without tilting", "loader arm", "bucket stays level", "pantograph", "desk lamp", "parallel bars", "coupling rod", "steering linkage", "four bar linkage"],
 "techniques": ["linkage"],
 "key_parts": ["18654", "32063", "32556b", "40490"],
 "section": "parallelogram-linkage.ldr",
 "model": "examples/technic-techniques/parallelogram-linkage/model.mpd",
 "model_sha256": "15cf6f7bfaf6e6107721b2f9a680632deb58910d68fb8faa88411d3c7eccadc5",
 "parts_digest": "555899bc3157a9f3",
 "plan": "examples/technic-techniques/parallelogram-linkage/plan.json",
 "preview": "examples/technic-techniques/parallelogram-linkage/image.png",
 "source": "https://github.com/kovzol/lego-linkages"
}]
```
