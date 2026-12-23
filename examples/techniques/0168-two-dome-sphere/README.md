# Small smooth sphere from two 4x4 domes

![Small smooth sphere from two 4x4 domes](image.png)

- **Need:** a smooth ball about four studs across
- **How it works:** Two 1x3 plates face each other with two thin length-3 beams between them, each beam's middle hole on an end stud of the plates. The beams are swung 15 degrees so their ends reach out to the inside of two opposed 4x4 domes, which close into a ball.
- **Numbers:** Sphere about 80 LDU (4 studs) across. Beams turned 15 degrees each way; plates 60 LDU long; two domes facing opposite ways.
- **Key parts:** 86500 4x4 dome forming one half of the ball; 6632 thin length-3 beam, angled to bear against the inside of the domes; 3623 1x3 plate; a facing pair sandwiches the two beams
- **Mount:** No free studs or holes are exposed on the outside; the ball rests or sits in a cradle.
- **Adapt:** Change the colours of the domes for planets, eggs or capsules. Keep the beam angle so the ends still reach the domes.
- **Care:** The domes are held only by friction against the inner parts, with no stud joint.

## Place it

```json
"assets": ["../../examples/techniques/0168-two-dome-sphere/model.mpd"]

{"id": "two-dome-sphere", "ref": "0168 - dome-ball.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 15 White, 14 Yellow, 25 Orange. Add `"recolour": {"15": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0168 - dome-ball.ldr` | result | The closed white ball with its inner spreader. | see Mount: no free stud or underside that a host can reach |
| `0168 - see-through-dome-ball.ldr` | other view | The same ball with clear domes to show the inside. | – |

Source: [brick.camp 0168](https://brick.camp/entry/dome-on-technic-beam-sphere/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0168",
 "title": "Small smooth sphere from two 4x4 domes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a smooth ball about four studs across. Two 1x3 plates face each other with two thin length-3 beams between them, each beam's middle hole on an end stud of the plates. The beams are swung 15 degrees so their ends reach out to the inside of two opposed 4x4 domes, which close into a ball.",
 "aliases": ["technique:0168"],
 "families": ["technique", "solids"],
 "subjects": ["small ball", "sphere shape", "planet or moon", "capsule toy ball", "globe", "round bomb or buoy", "two hemispheres joined", "hidden core inside dome"],
 "techniques": ["sphere"],
 "key_parts": ["3623", "6632", "86500"],
 "section": "0168 - dome-ball.ldr",
 "model": "examples/techniques/0168-two-dome-sphere/model.mpd",
 "model_sha256": "e3498770a4df397d347de6aa2ff8ab58a38c0ab98b13c8ddc25562e698437259",
 "parts_digest": "9387b21d8cd1b160",
 "preview": "examples/techniques/0168-two-dome-sphere/image.png",
 "source": "https://brick.camp/entry/dome-on-technic-beam-sphere/"
}]
```
