# Draw a nearly straight line with three bars (Chebyshev's linkage)

![Draw a nearly straight line with three bars (Chebyshev's linkage)](image.png)

- **Need:** a point that moves straight beside the base, with few parts.
- **Used for:** straight guides that are pushed to and fro, for the same problem that James Watt had with his steam engine ([Chebyshev linkage](https://en.wikipedia.org/wiki/Chebyshev_linkage))
- **Choose it when:** the line must run parallel to the base, both pivots must be on the same side of it, and three moving bars must do.
- **Leave it when:** a motor turns all the way round, because neither rocker can: take `technique-lambda-linkage`, which draws the same line; or the line must be exact: take `technique-peaucellier-linkage`.
- **How it works:** Two long rockers cross each other and carry a short coupler between their ends. While they swing, the middle of the coupler keeps almost the same distance from the base. When the rockers open, it returns on an arc.
- **Numbers:** Pivots 8 studs apart, rockers 10, coupler 4 (ratio 4 : 5 : 2). The line is 8 studs from the frame and parallel to it; the output stays within 1 LDU of it for 135 LDU (6.8 studs), until rocker-b meets the output pin.
- **Key parts:** 32525 the two rockers, in different layers so that they can cross; 32316 the coupler, with the output in its middle hole; 18654 one-hole spacers fill the empty layers; 32556b long frictionless pin through three layers.
- **Adapt:** Keep the ratio 4 : 5 : 2. Put the output pin on the frame side of the coupler (`"side": "+Y"`) and the stroke grows to 154 LDU.

## Build it

Copy this section into your plan and change the colours:

```json
{"name": "chebyshev-linkage.ldr",
 "description": "Rockers crossed: the output is on the straight part of its path.",
 "mechanism": {"ground": "frame", "input": "rocker-a", "outputs": ["coupler", "rocker-b"]},
 "steps": [[
  {"id": "frame", "ref": "32278.dat", "colour": 4, "at": [0, 0, 0]},
  {"id": "base", "ref": "40490.dat", "colour": 14, "join": {"to": "frame", "holes": {"hole-10": "hole-7", "hole-4": "hole-1"}, "side": "-Y", "pins": "3673.dat"}},
  {"id": "rocker-b", "ref": "32525.dat", "colour": 72, "join": {"to": "base", "holes": {"hole-8": "hole-0"}, "side": "-Y", "roll": 127.61, "pins": "3673.dat"}},
  {"id": "spacer-a", "ref": "18654.dat", "colour": 72, "join": {"to": "base", "holes": {"hole-0": "hole-0"}, "side": "-Y", "pins": false}},
  {"id": "rocker-a", "ref": "32525.dat", "colour": 72, "join": {"to": "spacer-a", "holes": {"hole-0": "hole-10"}, "side": "-Y", "roll": -126.11, "pins": false}},
  {"id": "spacer-c", "ref": "18654.dat", "colour": 72, "join": {"to": "rocker-a", "holes": {"hole-0": "hole-0"}, "side": "+Y", "pins": false}},
  {"id": "coupler", "ref": "32316.dat", "colour": 15, "join": {"to": "rocker-b", "holes": {"hole-10": "hole-0"}, "side": "+Y", "roll": -2.25, "pins": "3673.dat"}},
  {"id": "pin-1", "ref": "32556b.dat", "colour": 71, "on": {"to": "rocker-a", "hole": "hole-10", "pin": "grip-0", "side": "+Y"}},
  {"id": "pin-2", "ref": "32556b.dat", "colour": 71, "on": {"to": "rocker-a", "hole": "hole-0", "pin": "grip-0", "side": "+Y"}},
  {"id": "output", "ref": "3673.dat", "colour": 71, "on": {"to": "coupler", "hole": "hole-2", "pin": "grip-0", "side": "-Y"}}]]}
```

It lies flat with the frame at the bottom. This stands it on the front of `BEAM`, a beam or Technic brick along X with 15 holes or more:

```json
{"id": "chebyshev-linkage", "ref": "chebyshev-linkage.ldr", "colour": 16, "join": {"to": "BEAM", "holes": {"hole-0": "frame/hole-0", "hole-14": "frame/hole-14"}, "side": "-Z", "flip": true}}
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
| `rocker-b` | 127.61 | 140.76 | 134.82 | 109.13 |
| `rocker-a` | -126.11 | -80.82 | -116.79 | -138.78 |
| `coupler` | -2.25 | -117.55 | -27.27 | 45.59 |
| output at X, Z | -160, -2 | -162, -93 | -160, -25 | -160, 42 |

## Other versions

Their sections are in [plan.json](plan.json), ready to copy too.

- `chebyshev-linkage - open.ldr`: The same linkage with the rockers opened: the output is on the curved part of its path.

  ![chebyshev-linkage - open](image-open.png)

Source: [lego-linkages](https://github.com/kovzol/lego-linkages) by Zoltán Kovács, [GPL-3.0](../LICENSE). Friction pins were replaced by frictionless ones so that the joints turn; bars were named and described here.

```ldraw-knowledge
[{
 "id": "technique-chebyshev-linkage",
 "title": "Draw a nearly straight line with three bars (Chebyshev's linkage)",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a point that moves straight beside the base, with few parts. Two long rockers cross each other and carry a short coupler between their ends. While they swing, the middle of the coupler keeps almost the same distance from the base. When the rockers open, it returns on an arc.",
 "aliases": ["technique:chebyshev-linkage"],
 "families": ["technique", "technic", "linkages"],
 "subjects": ["straight line motion", "nearly straight line", "crossed bars", "line parallel to the base", "three bar straight guide", "approximate straight line"],
 "techniques": ["linkage"],
 "key_parts": ["18654", "32316", "32525", "32556b"],
 "section": "chebyshev-linkage.ldr",
 "model": "examples/technic-techniques/chebyshev-linkage/model.mpd",
 "model_sha256": "f95d4e1045e7fe812509d1ed16e98e6c3ed02f29db164d3a5c739c2405020064",
 "parts_digest": "f0e4715c49df4de2",
 "plan": "examples/technic-techniques/chebyshev-linkage/plan.json",
 "preview": "examples/technic-techniques/chebyshev-linkage/image.png",
 "source": "https://github.com/kovzol/lego-linkages"
}]
```
