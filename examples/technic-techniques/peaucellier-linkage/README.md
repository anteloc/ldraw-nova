# Draw an exactly straight line with pins only (Peaucellier's linkage)

![Draw an exactly straight line with pins only (Peaucellier's linkage)](image.png)

- **Need:** an exactly straight line from nothing but beams and pins.
- **Used for:** the first linkage to turn a circle into an exact straight line (1864); reportedly used in an engine that ventilated the Houses of Parliament, and today mostly for teaching ([Peaucellier–Lipkin linkage](https://en.wikipedia.org/wiki/Peaucellier%E2%80%93Lipkin_linkage))
- **Choose it when:** the line must be exact over a long stroke; an arc is needed that is too large for a compass; or the mechanism itself is the exhibit.
- **Leave it when:** space or parts are short: it needs seven moving bars, and every joint adds play. For most models `technique-watt-linkage` or `technique-lambda-linkage` is straight enough.
- **How it works:** Two long arms from one pivot hold the side corners of a rhombus. The inner and the outer corner then always lie in line with that pivot, and the product of their distances to it stays constant. A crank moves the inner corner on a circle through the pivot, and that turns the path of the outer corner into a straight line.
- **Numbers:** Crank 3 studs, pivots 3 apart, arms 8, rhombus sides 4. The line is at a right angle to the frame, 4 studs beyond its end and 8 from the pivot of the arms: exact for 176 LDU (8.8 studs), until the crank meets arm-a. The long version (4, 4, 10, 5) reaches 275 LDU.
- **Key parts:** 32316 crank and rhombus sides; 40490 the long arms; 32556b long frictionless pin through the three layers of a corner; 32063 rhombus sides of the long version.
- **Adapt:** The crank must be exactly as long as the distance between the two pivots. Then the line is (arm x arm - side x side) / (2 x crank) from the pivot of the arms. If crank and distance differ a little, the output draws a very large arc instead.

## Build it

Copy this section into your plan and change the colours:

```json
{"name": "peaucellier-linkage.ldr",
 "description": "Seven moving bars; arms of 8 studs and a rhombus of 4.",
 "mechanism": {"ground": "frame", "input": "crank", "outputs": ["outer-a", "outer-b", "arm-a", "arm-b"]},
 "steps": [[
  {"id": "frame", "ref": "32278.dat", "colour": 4, "at": [0, 0, 0]},
  {"id": "base", "ref": "32525.dat", "colour": 72, "join": {"to": "frame", "holes": {"hole-0": "hole-0", "hole-10": "hole-10"}, "side": "-Y", "pins": "3673.dat"}},
  {"id": "crank", "ref": "32316.dat", "colour": 0, "join": {"to": "base", "holes": {"hole-1": "hole-0"}, "side": "-Y", "roll": -113.92, "pins": "3673.dat"}},
  {"id": "arm-a", "ref": "40490.dat", "colour": 14, "join": {"to": "base", "holes": {"hole-4": "hole-0"}, "side": "-Y", "roll": -122.58, "pins": false}},
  {"id": "arm-b", "ref": "40490.dat", "colour": 14, "join": {"to": "arm-a", "holes": {"hole-0": "hole-8"}, "side": "-Y", "roll": 8.66, "pins": false}},
  {"id": "inner-b", "ref": "32316.dat", "colour": 15, "join": {"to": "crank", "holes": {"hole-3": "hole-4"}, "side": "+Y", "roll": 22.62, "pins": false}},
  {"id": "inner-a", "ref": "32316.dat", "colour": 15, "join": {"to": "crank", "holes": {"hole-3": "hole-4"}, "side": "-Y", "roll": 88.69, "pins": false}},
  {"id": "outer-a", "ref": "32316.dat", "colour": 15, "join": {"to": "arm-a", "holes": {"hole-8": "hole-4"}, "side": "+Y", "roll": 22.62, "pins": false}},
  {"id": "outer-b", "ref": "32316.dat", "colour": 15, "join": {"to": "inner-b", "holes": {"hole-0": "hole-0"}, "side": "-Y", "roll": -91.31, "pins": false}},
  {"id": "pin-1", "ref": "32556b.dat", "colour": 71, "on": {"to": "inner-a", "hole": "hole-4", "pin": "grip-0", "side": "+Y"}},
  {"id": "pin-2", "ref": "32556b.dat", "colour": 71, "on": {"to": "arm-b", "hole": "hole-8", "pin": "grip-0", "side": "+Y"}},
  {"id": "pin-3", "ref": "32556b.dat", "colour": 71, "on": {"to": "inner-a", "hole": "hole-0", "pin": "grip-0", "side": "+Y"}},
  {"id": "output", "ref": "3673.dat", "colour": 71, "on": {"to": "outer-a", "hole": "hole-0", "pin": "grip-0", "side": "-Y"}},
  {"id": "pin-4", "ref": "32556b.dat", "colour": 71, "on": {"to": "arm-b", "hole": "hole-0", "pin": "grip-0", "side": "+Y"}}]]}
```

It lies flat with the frame at the bottom. This stands it on the front of `BEAM`, a beam or Technic brick along X with 14 holes or more:

```json
{"id": "peaucellier-linkage", "ref": "peaucellier-linkage.ldr", "colour": 16, "join": {"to": "BEAM", "holes": {"hole-0": "frame/hole-14", "hole-13": "frame/hole-1"}, "side": "-Z", "flip": true}}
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
| `crank` | -113.92 | 158.08 | -140.61 | -95.52 |
| `arm-a` | -122.58 | -162.3 | -132.45 | -120.12 |
| `arm-b` | 8.66 | -39.62 | -8.16 | 24.61 |
| `inner-b` | 22.62 | 84.56 | 49.45 | -4.95 |
| `inner-a` | 88.69 | 62.65 | 88.84 | 79.53 |
| `outer-a` | 22.62 | 84.56 | 49.45 | -4.95 |
| `outer-b` | -91.31 | -117.35 | -91.16 | -100.47 |
| output at X, Z | 104, -220 | -31, -220 | 57, -220 | 145, -220 |

## Other versions

Their sections are in [plan.json](plan.json), ready to copy too.

- `peaucellier-linkage - long-stroke.ldr`: Arms of 10 studs and a rhombus of 5 thin beams: a line of 13.7 studs instead of 8.8, with more play.

  ![peaucellier-linkage - long-stroke](image-long-stroke.png)

- `peaucellier-linkage - cell-without-crank.ldr`: The same cell without the crank. It has two free motions: add the crank to get the line.

  ![peaucellier-linkage - cell-without-crank](image-cell-without-crank.png)

Source: [lego-linkages](https://github.com/kovzol/lego-linkages) by Zoltán Kovács, [GPL-3.0](../LICENSE). Friction pins were replaced by frictionless ones so that the joints turn; bars were named and described here.

```ldraw-knowledge
[{
 "id": "technique-peaucellier-linkage",
 "title": "Draw an exactly straight line with pins only (Peaucellier's linkage)",
 "kind": "technique",
 "scope": "construction",
 "lesson": "an exactly straight line from nothing but beams and pins. Two long arms from one pivot hold the side corners of a rhombus. The inner and the outer corner then always lie in line with that pivot, and the product of their distances to it stays constant. A crank moves the inner corner on a circle through the pivot, and that turns the path of the outer corner into a straight line.",
 "aliases": ["technique:peaucellier-linkage"],
 "families": ["technique", "technic", "linkages"],
 "subjects": ["exact straight line", "perfect straight line", "straight line motion", "inversor", "large radius arc", "rhombus on two long arms", "mathematical linkage", "engine ventilation"],
 "techniques": ["linkage"],
 "key_parts": ["32063", "32316", "32556b", "40490"],
 "section": "peaucellier-linkage.ldr",
 "model": "examples/technic-techniques/peaucellier-linkage/model.mpd",
 "model_sha256": "eb4f7cb2e094bca1c418b077cb36c0c5570c821b87c553003792aa49ea0c19f0",
 "parts_digest": "2f9f786391d38bd8",
 "plan": "examples/technic-techniques/peaucellier-linkage/plan.json",
 "preview": "examples/technic-techniques/peaucellier-linkage/image.png",
 "source": "https://github.com/kovzol/lego-linkages"
}]
```
