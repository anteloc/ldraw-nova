# Guide a point along a nearly straight line without a slider (Watt's linkage)

![Guide a point along a nearly straight line without a slider (Watt's linkage)](image.png)

- **Need:** a point that must move straight up and down, with nothing for it to slide in.
- **Used for:** the piston rod of James Watt's beam engine of 1784; today it keeps the rear axle of many cars and trucks centred while the wheels move up and down ([Watt's linkage](https://en.wikipedia.org/wiki/Watt%27s_linkage))
- **Choose it when:** something pushes the point sideways and it must not give way: a live axle, a piston rod, a lift platform. Two arms pull from opposite sides, so side loads end in the frame.
- **Leave it when:** the stroke is longer than the straight part, because the full path is a figure of eight; or there is no room for an arm on both sides. A single rod ([Panhard rod](https://en.wikipedia.org/wiki/Panhard_rod)) needs less room but swings on an arc.
- **How it works:** Two arms of equal length swing about fixed pivots on opposite sides and a short coupler joins their ends. One arm end curves left while the other curves right, and in the middle of the coupler the two curves cancel. 3-4-5 triangles of beams hold the two posts at a right angle to the frame.
- **Numbers:** Arms 8 studs, coupler 4, pivots 14 apart along the frame and 4 across. The output stays within 1 LDU of a straight line for 187 LDU (9.4 studs), and within half an LDU for 99. The line crosses the frame at a right angle at its middle hole, from 3.3 to 12.7 studs out.
- **Key parts:** 40490 the arms; 32316 the coupler, with the output in its middle hole; 32063 two side by side make each brace: 5 studs, the long side of a 3-4-5 triangle; 32525 the posts; 3673 frictionless pivots.
- **Adapt:** Keep arms : coupler at 2 : 1. Pivots 15 apart instead of 14 make a straighter guide: within half an LDU for 155 LDU. In a model with its own frame, drop the posts and braces and put the two pivots there. For a car, fix the frame across the chassis and pin the middle of the coupler to the axle.

## Build it

Copy this section into your plan and change the colours:

```json
{"name": "watt-linkage.ldr",
 "description": "Watt's linkage on a braced frame.",
 "mechanism": {"ground": "frame", "input": "arm-a", "outputs": ["coupler", "arm-b"]},
 "steps": [[
  {"id": "frame", "ref": "32278.dat", "colour": 4, "at": [0, 0, 0]},
  {"id": "brace-a", "ref": "32063.dat", "colour": 0, "join": {"to": "frame", "holes": {"hole-4": "hole-0"}, "side": "-Y", "roll": -143.13, "pins": false}},
  {"id": "brace-a2", "ref": "32063.dat", "colour": 0, "join": {"to": "brace-a", "holes": {"hole-0": "hole-0", "hole-5": "hole-5"}, "side": "-Y", "pins": false}},
  {"id": "spacer-a", "ref": "18654.dat", "colour": 72, "join": {"to": "frame", "holes": {"hole-0": "hole-0"}, "side": "-Y", "pins": false}},
  {"id": "post-a", "ref": "32525.dat", "colour": 72, "join": {"to": "brace-a2", "holes": {"hole-5": "hole-7"}, "side": "-Y", "roll": 90, "pins": false}},
  {"id": "brace-b", "ref": "32063.dat", "colour": 0, "join": {"to": "frame", "holes": {"hole-10": "hole-0"}, "side": "-Y", "roll": -36.87, "pins": false}},
  {"id": "brace-b2", "ref": "32063.dat", "colour": 0, "join": {"to": "brace-b", "holes": {"hole-0": "hole-0", "hole-5": "hole-5"}, "side": "-Y", "pins": false}},
  {"id": "spacer-b", "ref": "18654.dat", "colour": 72, "join": {"to": "frame", "holes": {"hole-14": "hole-0"}, "side": "-Y", "pins": false}},
  {"id": "post-b", "ref": "32525.dat", "colour": 72, "join": {"to": "brace-b2", "holes": {"hole-5": "hole-7"}, "side": "-Y", "roll": 90, "pins": false}},
  {"id": "arm-a", "ref": "40490.dat", "colour": 226, "join": {"to": "post-a", "holes": {"hole-4": "hole-8"}, "side": "-Y", "roll": 176.52, "pins": "3673.dat"}},
  {"id": "arm-b", "ref": "40490.dat", "colour": 226, "join": {"to": "post-b", "holes": {"hole-0": "hole-8"}, "side": "-Y", "roll": -0.3, "pins": "3673.dat"}},
  {"id": "coupler", "ref": "32316.dat", "colour": 15, "join": {"to": "arm-a", "holes": {"hole-0": "hole-0"}, "side": "+Y", "roll": 119.75, "pins": "3673.dat"}},
  {"id": "pin-1", "ref": "3673.dat", "colour": 71, "on": {"to": "frame", "hole": "hole-4", "pin": "grip-0", "side": "-Y"}},
  {"id": "pin-2", "ref": "3673.dat", "colour": 71, "on": {"to": "post-a", "hole": "hole-7", "pin": "grip-0", "side": "+Y"}},
  {"id": "pin-3", "ref": "32556b.dat", "colour": 71, "on": {"to": "post-a", "hole": "hole-10", "pin": "grip-0", "side": "+Y"}},
  {"id": "pin-4", "ref": "3673.dat", "colour": 71, "on": {"to": "arm-b", "hole": "hole-0", "pin": "grip-0", "side": "+Y"}},
  {"id": "output", "ref": "3673.dat", "colour": 71, "on": {"to": "coupler", "hole": "hole-2", "pin": "grip-0", "side": "+Y"}},
  {"id": "pin-5", "ref": "3673.dat", "colour": 71, "on": {"to": "frame", "hole": "hole-10", "pin": "grip-0", "side": "-Y"}},
  {"id": "pin-6", "ref": "3673.dat", "colour": 71, "on": {"to": "post-b", "hole": "hole-7", "pin": "grip-0", "side": "+Y"}},
  {"id": "pin-7", "ref": "32556b.dat", "colour": 71, "on": {"to": "post-b", "hole": "hole-10", "pin": "grip-0", "side": "+Y"}}]]}
```

It lies flat with the frame at the bottom. This stands it on the front of `BEAM`, a beam or Technic brick along X with 13 holes or more:

```json
{"id": "watt-linkage", "ref": "watt-linkage.ldr", "colour": 16, "join": {"to": "BEAM", "holes": {"hole-0": "frame/hole-13", "hole-12": "frame/hole-1"}, "side": "-Z", "flip": true}}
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
| `arm-a` | 176.52 | -144.75 | 178.1 | 143.5 |
| `arm-b` | -0.3 | -36.45 | -1.91 | 35.29 |
| `coupler` | 119.75 | 75.05 | 119.85 | 74.94 |
| output at X, Z | 164, -0 | 66, 1 | 160, 0 | 254, -1 |

Source: [lego-linkages](https://github.com/kovzol/lego-linkages) by Zoltán Kovács, [GPL-3.0](../LICENSE). Friction pins were replaced by frictionless ones so that the joints turn; bars were named and described here.

```ldraw-knowledge
[{
 "id": "technique-watt-linkage",
 "title": "Guide a point along a nearly straight line without a slider (Watt's linkage)",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a point that must move straight up and down, with nothing for it to slide in. Two arms of equal length swing about fixed pivots on opposite sides and a short coupler joins their ends. One arm end curves left while the other curves right, and in the middle of the coupler the two curves cancel. 3-4-5 triangles of beams hold the two posts at a right angle to the frame.",
 "aliases": ["technique:watt-linkage"],
 "families": ["technique", "technic", "linkages"],
 "subjects": ["keep the rear axle centred", "live axle", "piston rod guide", "beam engine parallel motion", "steam engine", "straight line motion", "nearly straight line", "suspension without sideways movement", "guide without a slider"],
 "techniques": ["linkage"],
 "key_parts": ["32063", "32316", "32525", "3673", "40490"],
 "section": "watt-linkage.ldr",
 "model": "examples/technic-techniques/watt-linkage/model.mpd",
 "model_sha256": "fe6b11280c90a566476fae00c485ffa079e3dd1bca28d9951ccd29691aa9bc25",
 "parts_digest": "94f64d5981b4e70e",
 "plan": "examples/technic-techniques/watt-linkage/plan.json",
 "preview": "examples/technic-techniques/watt-linkage/image.png",
 "source": "https://github.com/kovzol/lego-linkages"
}]
```
