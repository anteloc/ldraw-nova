# Two eight-blade rotors locked together by bars

![Two eight-blade rotors locked together by bars](image.png)

- **Need:** a finned drum or rotor with rods around it
- **How it works:** Two eight-blade propellers lie flat, one above the other, each on its own axle, the second turned 45 degrees. Eight 3L bars stand in a circle and pass through the notches between the blades of both.
- **Numbers:** 8-fold symmetry, bars every 45 degrees on a 20 LDU radius; rotors 20 LDU apart; bars 60 LDU long; two 3L axles end to end, 120 LDU.
- **Key parts:** 41530 eight-blade propeller with notches that take the bars; 87994 3L bar running through both rotors; 4519 3L axle in the centre of each rotor
- **Mount:** Mount on the central axle at the top or bottom end.
- **Adapt:** Stack more propellers along longer bars and axle; keep the bars at radius 20 LDU and 45 degrees apart. A single long axle may replace the two short ones if the holes are aligned.
- **Care:** Bars are held only by the notches. The two axles meet end to end and are not one shaft.

## Place it

```json
"assets": ["../../examples/techniques/0256-barred-blades/model.mpd"]

{"id": "barred-blades", "ref": "0256.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 70 Reddish_Brown, 71 Light_Bluish_Grey, 0 Black. Add `"recolour": {"70": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0256.ldr` | result | Two stacked propellers with eight bars through their notches around a central axle. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0256](https://brick.camp/entry/barred-blades/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0256",
 "title": "Two eight-blade rotors locked together by bars",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a finned drum or rotor with rods around it. Two eight-blade propellers lie flat, one above the other, each on its own axle, the second turned 45 degrees. Eight 3L bars stand in a circle and pass through the notches between the blades of both.",
 "aliases": ["technique:0256"],
 "families": ["technique", "rings"],
 "subjects": ["jet engine core", "turbine", "rotor with rods", "radiator fins", "reactor core", "eight pointed star", "cylinder cooling fins", "thruster"],
 "techniques": ["axle turn 45", "star 8"],
 "key_parts": ["41530", "4519", "87994"],
 "section": "0256.ldr",
 "model": "examples/techniques/0256-barred-blades/model.mpd",
 "model_sha256": "945cd716ba2557a9faaf768ef17fe12acf03f43c3e8e5490dacd40fbb12c8fb1",
 "parts_digest": "a2bb5899199e5191",
 "preview": "examples/techniques/0256-barred-blades/image.png",
 "source": "https://brick.camp/entry/barred-blades/"
}]
```
