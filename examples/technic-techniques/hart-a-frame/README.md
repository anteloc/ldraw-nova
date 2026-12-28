# Draw an exactly straight line over the middle of a base (Hart's A-frame)

![Draw an exactly straight line over the middle of a base (Hart's A-frame)](image.png)

- **Need:** an exactly straight line that rises from the middle of a base.
- **Used for:** teaching; I found no industrial use ([Hart's inversors](https://en.wikipedia.org/wiki/Hart%27s_inversors))
- **Choose it when:** a load must move exactly at a right angle to its base and over its middle: a press or a lift.
- **Leave it when:** the sizes must fit something else, because all its proportions are fixed; for a nearly straight line `technique-watt-linkage` needs three moving bars instead of five.
- **How it works:** Two legs and a crossbar make the letter A, and two rods join the free ends of the legs. The point where the rods meet is always as far from one leg pivot as from the other, so it can only move along the line midway between them.
- **Numbers:** Leg pivots 8 studs apart, legs 8, crossbar 4 at 6 studs from the pivots, rods 4. The line is at a right angle to the frame through its middle hole: exact for 183 LDU (9.2 studs), from 2.2 to 11.3 studs out. The version with fewer parts reaches 93 LDU.
- **Key parts:** 40490 the legs; 32316 crossbar and rods; 32523 raises the pivot of leg-a one layer; 32063 two side by side raise the pivot of leg-b; 32556b long frictionless pin through three layers.
- **Adapt:** Keep pivots : legs : crossbar : rods : crossbar height at 4 : 4 : 2 : 2 : 3. Mirror a second linkage onto the same output to carry a wide load.

## Build it

Copy this section into your plan and change the colours:

```json
{"name": "hart-a-frame.ldr",
 "description": "Both legs on raised pivots, so the bars pass each other: the longer stroke.",
 "mechanism": {"ground": "frame", "input": "leg-a", "outputs": ["rod-a", "rod-b", "leg-b"]},
 "steps": [[
  {"id": "frame", "ref": "32278.dat", "colour": 4, "at": [0, 0, 0]},
  {"id": "base-a", "ref": "32523.dat", "colour": 72, "join": {"to": "frame", "holes": {"hole-1": "hole-0", "hole-2": "hole-1"}, "side": "-Y", "pins": "3673.dat"}},
  {"id": "base-b", "ref": "32063.dat", "colour": 0, "join": {"to": "frame", "holes": {"hole-9": "hole-5", "hole-14": "hole-0"}, "side": "-Y", "pins": false}},
  {"id": "base-b2", "ref": "32063.dat", "colour": 0, "join": {"to": "base-b", "holes": {"hole-5": "hole-5", "hole-3": "hole-3", "hole-0": "hole-0"}, "side": "-Y", "pins": false}},
  {"id": "leg-a", "ref": "40490.dat", "colour": 14, "join": {"to": "base-a", "holes": {"hole-2": "hole-0"}, "side": "-Y", "roll": -70.67, "pins": "3673.dat"}},
  {"id": "spacer-b", "ref": "18654.dat", "colour": 72, "join": {"to": "base-b2", "holes": {"hole-3": "hole-0"}, "side": "-Y", "pins": false}},
  {"id": "leg-b", "ref": "40490.dat", "colour": 14, "join": {"to": "spacer-b", "holes": {"hole-0": "hole-0"}, "side": "-Y", "roll": -109.62, "pins": false}},
  {"id": "spacer-c", "ref": "18654.dat", "colour": 72, "join": {"to": "leg-b", "holes": {"hole-6": "hole-0"}, "side": "+Y", "pins": false}},
  {"id": "crossbar", "ref": "32316.dat", "colour": 15, "join": {"to": "leg-a", "holes": {"hole-6": "hole-0"}, "side": "+Y", "roll": -0.15, "pins": "3673.dat"}},
  {"id": "rod-a", "ref": "32316.dat", "colour": 15, "join": {"to": "leg-a", "holes": {"hole-8": "hole-0"}, "side": "-Y", "roll": -70.24, "pins": "3673.dat"}},
  {"id": "rod-b", "ref": "32316.dat", "colour": 15, "join": {"to": "leg-b", "holes": {"hole-8": "hole-0"}, "side": "-Y", "roll": -109.18, "pins": "3673.dat"}},
  {"id": "pin-1", "ref": "3673.dat", "colour": 71, "on": {"to": "frame", "hole": "hole-9", "pin": "grip-0", "side": "-Y"}},
  {"id": "pin-2", "ref": "32556b.dat", "colour": 71, "on": {"to": "leg-b", "hole": "hole-0", "pin": "grip-0", "side": "+Y"}},
  {"id": "pin-3", "ref": "3673.dat", "colour": 71, "on": {"to": "frame", "hole": "hole-14", "pin": "grip-0", "side": "-Y"}},
  {"id": "pin-4", "ref": "32556b.dat", "colour": 71, "on": {"to": "leg-b", "hole": "hole-6", "pin": "grip-0", "side": "+Y"}},
  {"id": "output", "ref": "3673.dat", "colour": 71, "on": {"to": "rod-a", "hole": "hole-4", "pin": "grip-0", "side": "-Y"}}]]}
```

It lies flat with the frame at the bottom. This stands it on the front of `BEAM`, a beam or Technic brick along X with 14 holes or more:

```json
{"id": "hart-a-frame", "ref": "hart-a-frame.ldr", "colour": 16, "join": {"to": "BEAM", "holes": {"hole-0": "frame/hole-13", "hole-13": "frame/hole-0"}, "side": "-Z", "flip": true}}
```

It then points up; swap the two `frame/` holes to make it hang down. Your own beam can replace the frame: start the joins at its holes. The pins turn freely: what holds the pose is the model around it, such as the load, a motor or a second support.

The pin `output` joins two bars here. Make it a `32556b.dat`: its free end, on the side away from the frame, carries your load. Put any part with a pin hole there:

```json
{"id": "load", "ref": "18654.dat", "colour": 25, "on": {"to": "output", "hole": "hole-0", "pin": "grip-2"}}
```

## Poses

The `roll` of each bar, in degrees. Every pose is checked for clashes; use one column as a whole.

| Bar | as drawn | start | middle | end |
|---|---|---|---|---|
| `leg-a` | -70.67 | -47.73 | -88.55 | -70.5 |
| `leg-b` | -109.62 | -170.86 | -149.91 | -109.44 |
| `crossbar` | -0.15 | -119.34 | -48.38 | 0.03 |
| `rod-a` | -70.24 | 110.2 | 18.29 | -70.59 |
| `rod-b` | -109.18 | -12.93 | -43.07 | -109.54 |
| output at X, Z | 226, 0 | 43, 0 | 135, 0 | 226, 0 |

## Other versions

Their sections are in [plan.json](plan.json), ready to copy too.

- `hart-a-frame - fewer-parts.ldr`: An earlier version with fewer parts and pivots in the frame itself: half the stroke, because bars of one layer meet.

  ![hart-a-frame - fewer-parts](image-fewer-parts.png)

Source: [lego-linkages](https://github.com/kovzol/lego-linkages) by Zoltán Kovács, [GPL-3.0](../LICENSE). Friction pins were replaced by frictionless ones so that the joints turn; bars were named and described here.

```ldraw-knowledge
[{
 "id": "technique-hart-a-frame",
 "title": "Draw an exactly straight line over the middle of a base (Hart's A-frame)",
 "kind": "technique",
 "scope": "construction",
 "lesson": "an exactly straight line that rises from the middle of a base. Two legs and a crossbar make the letter A, and two rods join the free ends of the legs. The point where the rods meet is always as far from one leg pivot as from the other, so it can only move along the line midway between them.",
 "aliases": ["technique:hart-a-frame"],
 "families": ["technique", "technic", "linkages"],
 "subjects": ["exact straight line", "straight up from the middle of a base", "press mechanism", "perpendicular line", "A shaped linkage", "straight line motion", "vertical lift with links"],
 "techniques": ["linkage"],
 "key_parts": ["32063", "32316", "32523", "32556b", "40490"],
 "section": "hart-a-frame.ldr",
 "model": "examples/technic-techniques/hart-a-frame/model.mpd",
 "model_sha256": "2defa64238e80880ea78c244a38f0b163b605d6a2a376e5957ea5282451bd3e6",
 "parts_digest": "eeef16b62265175b",
 "plan": "examples/technic-techniques/hart-a-frame/plan.json",
 "preview": "examples/technic-techniques/hart-a-frame/image.png",
 "source": "https://github.com/kovzol/lego-linkages"
}]
```
