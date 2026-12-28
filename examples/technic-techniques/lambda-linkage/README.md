# Turn a crank into a straight stroke and a lifted return (Chebyshev's lambda linkage)

![Turn a crank into a straight stroke and a lifted return (Chebyshev's lambda linkage)](image.png)

- **Need:** a motor or handle that turns, and a foot or finger that strokes straight and returns lifted.
- **Used for:** Chebyshev's [walking machine](https://en.etudes.ru/etudes/tchebyshev-plantigrade-machine/), shown in Paris in 1878; walking robots, vehicle suspensions and rover wheels ([lambda linkage](https://en.wikipedia.org/wiki/Chebyshev_lambda_linkage))
- **Choose it when:** a crank turns all the way round and the output must move along a long, even, straight stroke, then lift off and come back: legs, conveyors, feeders.
- **Leave it when:** the way back must be straight too, because the return bulges by 36 LDU; or one leg alone would have to carry a walker.
- **How it works:** The crank drives one end of a long coupler; a rocker holds the coupler's middle. The free end draws a path like a cap: a straight edge and an arc. It looks like the letter lambda.
- **Numbers:** Pivots 4 studs apart, crank 2, rocker 5, coupler 5 + 5. The line is 8 studs from the frame and parallel to it: within 1 LDU for 187 LDU (9.4 studs). The crank spends about 230 of its 360 degrees on it, at a nearly constant speed. The return runs on the far side, 36 LDU (1.8 studs) further from the frame.
- **Key parts:** 32523 the crank: 3 holes, 2 studs; 32525 the coupler: joints in holes 0 and 5, output in hole 10; 32063 two side by side make the rocker: there is no full-width beam with 6 holes; 3673 frictionless pivots; drive the crank by an axle if a motor turns it.
- **Adapt:** Keep crank : pivots : rocker : coupler at 2 : 4 : 5 : 10. For a walker, use legs in pairs, half a turn apart: each foot is down for more than half of the turn, so one of the two always stands.
- **Care:** The lift points away from the frame. For a leg, put the frame below the path and hang the foot from the output, kept upright by a parallelogram. With the frame above, the foot would push down on its way back.

## Build it

Copy this section into your plan and change the colours:

```json
{"name": "lambda-linkage.ldr",
 "description": "Chebyshev's lambda linkage: crank, rocker and one long coupler.",
 "mechanism": {"ground": "frame", "input": "crank", "outputs": ["coupler", "rocker"]},
 "steps": [[
  {"id": "frame", "ref": "32278.dat", "colour": 4, "at": [0, 0, 0]},
  {"id": "crank", "ref": "32523.dat", "colour": 72, "join": {"to": "frame", "holes": {"hole-6": "hole-2"}, "side": "-Y", "roll": 93.77, "pins": "3673.dat"}},
  {"id": "rocker", "ref": "32063.dat", "colour": 0, "join": {"to": "frame", "holes": {"hole-10": "hole-5"}, "side": "-Y", "roll": 91.48, "pins": false}},
  {"id": "rocker-2", "ref": "32063.dat", "colour": 0, "join": {"to": "rocker", "holes": {"hole-5": "hole-5", "hole-0": "hole-0"}, "side": "-Y", "pins": false}},
  {"id": "coupler", "ref": "32525.dat", "colour": 72, "join": {"to": "crank", "holes": {"hole-0": "hole-0"}, "side": "-Y", "roll": -36.91, "pins": "3673.dat"}},
  {"id": "pin-1", "ref": "3673.dat", "colour": 71, "on": {"to": "frame", "hole": "hole-10", "pin": "grip-0", "side": "-Y"}},
  {"id": "pin-2", "ref": "3673.dat", "colour": 71, "on": {"to": "coupler", "hole": "hole-5", "pin": "grip-0", "side": "+Y"}},
  {"id": "output", "ref": "3673.dat", "colour": 71, "on": {"to": "coupler", "hole": "hole-10", "pin": "grip-0", "side": "+Y"}}]]}
```

It lies flat with the frame at the bottom. This stands it on the front of `BEAM`, a beam or Technic brick along X with 15 holes or more:

```json
{"id": "lambda-linkage", "ref": "lambda-linkage.ldr", "colour": 16, "join": {"to": "BEAM", "holes": {"hole-0": "frame/hole-14", "hole-14": "frame/hole-0"}, "side": "-Z", "flip": true}}
```

It then points up; swap the two `frame/` holes to make it hang down. Your own beam can replace the frame: start the joins at its holes. The pins turn freely: what holds the pose is the model around it, such as the load, a motor or a second support.

The free end of the pin `output` carries your load. Put any part with a pin hole there:

```json
{"id": "load", "ref": "18654.dat", "colour": 25, "on": {"to": "output", "hole": "hole-0", "pin": "grip-1"}}
```

## Poses

The `roll` of each bar, in degrees. Every pose is checked for clashes; use one column as a whole.

| Bar | as drawn | start | middle | end | return |
|---|---|---|---|---|---|
| `crank` | 93.77 | -117.61 | 0.2 | 117.54 | -179.99 |
| `rocker` | 91.48 | 39.25 | 53.2 | 99.18 | 78.45 |
| `coupler` | -36.91 | -99.19 | -53.06 | -39.24 | -78.47 |
| output at X, Z | 160, 143 | 162, -33 | 160, 60 | 162, 153 | 196, 60 |

Source: [lego-linkages](https://github.com/kovzol/lego-linkages) by Zoltán Kovács, [GPL-3.0](../LICENSE). Friction pins were replaced by frictionless ones so that the joints turn; bars were named and described here.

```ldraw-knowledge
[{
 "id": "technique-lambda-linkage",
 "title": "Turn a crank into a straight stroke and a lifted return (Chebyshev's lambda linkage)",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a motor or handle that turns, and a foot or finger that strokes straight and returns lifted. The crank drives one end of a long coupler; a rocker holds the coupler's middle. The free end draws a path like a cap: a straight edge and an arc. It looks like the letter lambda.",
 "aliases": ["technique:lambda-linkage"],
 "families": ["technique", "technic", "linkages"],
 "subjects": ["walking leg", "walking robot", "walker mechanism", "legs that step", "crank to straight line", "straight line motion", "conveyor stroke", "walking beam", "lifted return"],
 "techniques": ["linkage"],
 "key_parts": ["32063", "32523", "32525", "3673"],
 "section": "lambda-linkage.ldr",
 "model": "examples/technic-techniques/lambda-linkage/model.mpd",
 "model_sha256": "bf1745cf5870074f8ba7fe7e9be39f00b04da4d98f52660852e44242e38b1f1a",
 "parts_digest": "b0cd59813b292ab9",
 "plan": "examples/technic-techniques/lambda-linkage/plan.json",
 "preview": "examples/technic-techniques/lambda-linkage/image.png",
 "source": "https://github.com/kovzol/lego-linkages"
}]
```
