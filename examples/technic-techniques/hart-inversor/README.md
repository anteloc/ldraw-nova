# Draw an exactly straight line with five bars (Hart's inversor)

![Draw an exactly straight line with five bars (Hart's inversor)](image.png)

- **Need:** an exactly straight line in a small space.
- **Used for:** teaching; I found no industrial use ([Hart's inversors](https://en.wikipedia.org/wiki/Hart%27s_inversors), 1874-75)
- **Choose it when:** the line must be exact, a short stroke is enough and Peaucellier's seven bars are too many.
- **Leave it when:** a nearly straight line will do, because `technique-watt-linkage` is simpler and three times as long in stroke; or there is no height for three layers of crossing bars.
- **How it works:** Two long and two short bars form a crossed parallelogram. The middles of long-a, short-a and short-b always lie on one line, and the product of the two distances from long-a's middle stays constant. The frame holds that middle, a crank moves the second on a circle, and the third draws a straight line.
- **Numbers:** Long bars 8 studs, short bars 4, crank 4, pivots 4 apart. The line is at a right angle to the frame, 1.5 studs beyond the pivot of long-a: exact for 59 LDU (3 studs).
- **Key parts:** 40490 the long bars; 32316 the short bars and the crank; 3673 frictionless pivots.
- **Adapt:** Keep long : short : crank : pivots at 2 : 1 : 1 : 1. Put the output pin on the other side of short-b and the stroke grows to 69 LDU.
- **Care:** When all four bars line up, the crossed parallelogram can open into a plain one and the line is lost.

## Build it

Copy this section into your plan and change the colours:

```json
{"name": "hart-inversor.ldr",
 "description": "Two long bars crossed between two short ones, driven by a crank.",
 "mechanism": {"ground": "frame", "input": "crank", "outputs": ["short-b", "long-a", "long-b"]},
 "steps": [[
  {"id": "frame", "ref": "32278.dat", "colour": 4, "at": [0, 0, 0]},
  {"id": "crank", "ref": "32316.dat", "colour": 15, "join": {"to": "frame", "holes": {"hole-4": "hole-0"}, "side": "-Y", "roll": 63.48, "pins": "3673.dat"}},
  {"id": "long-a", "ref": "40490.dat", "colour": 14, "join": {"to": "frame", "holes": {"hole-8": "hole-4"}, "side": "-Y", "roll": 93.68, "pins": "3673.dat"}},
  {"id": "short-a", "ref": "32316.dat", "colour": 15, "join": {"to": "crank", "holes": {"hole-4": "hole-2"}, "side": "-Y", "roll": 11.91, "pins": "3673.dat"}},
  {"id": "short-b", "ref": "32316.dat", "colour": 15, "join": {"to": "long-a", "holes": {"hole-0": "hole-0"}, "side": "-Y", "roll": 51.57, "pins": "3673.dat"}},
  {"id": "long-b", "ref": "40490.dat", "colour": 14, "join": {"to": "short-a", "holes": {"hole-0": "hole-0"}, "side": "-Y", "roll": -30.2, "pins": "3673.dat"}},
  {"id": "pin-1", "ref": "3673.dat", "colour": 71, "on": {"to": "short-a", "hole": "hole-4", "pin": "grip-0", "side": "+Y"}},
  {"id": "output", "ref": "3673.dat", "colour": 71, "on": {"to": "short-b", "hole": "hole-2", "pin": "grip-0", "side": "+Y"}},
  {"id": "pin-2", "ref": "3673.dat", "colour": 71, "on": {"to": "long-b", "hole": "hole-8", "pin": "grip-0", "side": "+Y"}}]]}
```

It lies flat with the frame at the bottom. This stands it on the front of `BEAM`, a beam or Technic brick along X with 15 holes or more:

```json
{"id": "hart-inversor", "ref": "hart-inversor.ldr", "colour": 16, "join": {"to": "BEAM", "holes": {"hole-0": "frame/hole-14", "hole-14": "frame/hole-0"}, "side": "-Z", "flip": true}}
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
| `crank` | 63.48 | 78.87 | 48.92 | 34.85 |
| `long-a` | 93.68 | 107.93 | 84.56 | 85.18 |
| `short-a` | 11.91 | -3.41 | 28.91 | 58.22 |
| `short-b` | 51.57 | 82.28 | 20 | -23.37 |
| `long-b` | -30.2 | -29.06 | -35.64 | -50.33 |
| output at X, Z | 49, 50 | 36, 50 | 66, 50 | 96, 50 |

Source: [lego-linkages](https://github.com/kovzol/lego-linkages) by Zoltán Kovács, [GPL-3.0](../LICENSE). Friction pins were replaced by frictionless ones so that the joints turn; bars were named and described here.

```ldraw-knowledge
[{
 "id": "technique-hart-inversor",
 "title": "Draw an exactly straight line with five bars (Hart's inversor)",
 "kind": "technique",
 "scope": "construction",
 "lesson": "an exactly straight line in a small space. Two long and two short bars form a crossed parallelogram. The middles of long-a, short-a and short-b always lie on one line, and the product of the two distances from long-a's middle stays constant. The frame holds that middle, a crank moves the second on a circle, and the third draws a straight line.",
 "aliases": ["technique:hart-inversor"],
 "families": ["technique", "technic", "linkages"],
 "subjects": ["exact straight line", "compact straight line", "crossed parallelogram", "antiparallelogram", "straight line motion", "inversor", "short exact stroke"],
 "techniques": ["linkage"],
 "key_parts": ["32316", "3673", "40490"],
 "section": "hart-inversor.ldr",
 "model": "examples/technic-techniques/hart-inversor/model.mpd",
 "model_sha256": "87c544a53db8d8fe337bf2cd9a29133542fa393287a756b74c2dcf7deb6f7e3f",
 "parts_digest": "3d3ed28718f48730",
 "plan": "examples/technic-techniques/hart-inversor/plan.json",
 "preview": "examples/technic-techniques/hart-inversor/image.png",
 "source": "https://github.com/kovzol/lego-linkages"
}]
```
