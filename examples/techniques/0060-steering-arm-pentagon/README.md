# Five-way pentagon hub from steering arms

![Five-way pentagon hub from steering arms](image.png)

- **Need:** a Technic hub with five arms spaced evenly at 72 degrees
- **How it works:** Five steering arms with connectors and five 1 x 3 cross blocks repeat around one axis, each pair turned 72 degrees from the last. Pins on the cross blocks and on the arms go into the pin holes of the arms and blocks, closing a five-sided core with a cross block sticking out at each corner.
- **Numbers:** 5 units at 72 degrees, 2 parts each; arm origins about 23 LDU and cross block origins about 53 LDU from the axis; cross blocks sit 10 LDU behind the arms along the axis; about 8 x 8 studs, 2 studs thick.
- **Key parts:** 32069 triangular steering arm that makes one fifth of the pentagon core; 32068 1 x 3 cross block used as the radiating arm with an axle hole at its end
- **Mount:** Each of the five outer ends has a free axle hole, and the black core shows pin holes near its corners. The axis of symmetry is Z in the model.
- **Adapt:** Extend each arm from its outer axle hole to make a larger star, wheel or rotor; all five units must stay identical.

## Place it

```json
"assets": ["../../examples/techniques/0060-steering-arm-pentagon/model.mpd"]

{"id": "steering-arm-pentagon", "ref": "0060.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 0 Black. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0060.ldr` | result | Black pentagon core with five yellow cross blocks radiating as a star. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0060](https://brick.camp/entry/technic-steering-arms-connector-pentagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0060",
 "title": "Five-way pentagon hub from steering arms",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a Technic hub with five arms spaced evenly at 72 degrees. Five steering arms with connectors and five 1 x 3 cross blocks repeat around one axis, each pair turned 72 degrees from the last. Pins on the cross blocks and on the arms go into the pin holes of the arms and blocks, closing a five-sided core with a cross block sticking out at each corner.",
 "aliases": ["technique:0060"],
 "families": ["technique", "angles"],
 "subjects": ["five pointed star Technic", "pentagon shape", "five fold symmetry hub", "rotor with five blades", "72 degree angle", "five spoke wheel centre", "star decoration", "radial engine frame"],
 "techniques": ["polygon 5", "star 5"],
 "key_parts": ["32068", "32069"],
 "section": "0060.ldr",
 "model": "examples/techniques/0060-steering-arm-pentagon/model.mpd",
 "model_sha256": "01debb556168a04eeaa85cadeec1418627eec8b50366d657bdfb6c2885e4524b",
 "parts_digest": "cd132c2f74c56cc7",
 "preview": "examples/techniques/0060-steering-arm-pentagon/image.png",
 "source": "https://brick.camp/entry/technic-steering-arms-connector-pentagon/"
}]
```
