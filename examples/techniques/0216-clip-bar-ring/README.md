# Full circle of clip bars like a wreath

![Full circle of clip bars like a wreath](image.png)

- **Need:** a thin open ring, wreath or wheel rim from one small part
- **How it works:** One small bar with clip is repeated 50 times, chained around the circle with each clip holding on to a neighbour. The pieces alternate between two slightly offset layers, and the small turn from each piece to the next closes the chain into a circle with the bars pointing outward.
- **Numbers:** 50 pieces, 25 in each of two layers; about 14.4 degrees between pieces of one layer; layers offset about 7 degrees and 7 LDU in depth; outer size about 8 x 8 studs, 2 studs deep; piece origins about 68 LDU from the centre.
- **Key parts:** 48729b the only part: its clip holds a neighbour and its bar sticks outward as a spoke or tooth
- **Mount:** No studs; hang or hold it by clips on its outward bars. In the model the ring stands vertical with a large open centre.
- **Adapt:** Use fewer pieces for a smaller circle or more for a larger one, keeping the two layers alternating and the same turn at every joint; one colour or two alternating colours.
- **Care:** The chain is flexible until it is closed; neighbouring pieces are drawn about 1 LDU into each other.

## Place it

```json
"assets": ["../../examples/techniques/0216-clip-bar-ring/model.mpd"]

{"id": "clip-bar-ring", "ref": "0216.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 72 Dark_Bluish_Grey, 0 Black. Add `"recolour": {"72": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0216.ldr` | result | Closed ring of 50 clip bars in two interleaved layers, bars pointing outward. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0216](https://brick.camp/entry/bar-1.5L-with-clip-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0216",
 "title": "Full circle of clip bars like a wreath",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a thin open ring, wreath or wheel rim from one small part. One small bar with clip is repeated 50 times, chained around the circle with each clip holding on to a neighbour. The pieces alternate between two slightly offset layers, and the small turn from each piece to the next closes the chain into a circle with the bars pointing outward.",
 "aliases": ["technique:0216"],
 "families": ["technique", "rings"],
 "subjects": ["christmas wreath", "round ring from small parts", "spiked wheel rim", "circular frame with teeth", "sun rays circle", "closed chain of clips", "halo or portal ring", "8 stud wide circle"],
 "techniques": ["circle"],
 "key_parts": ["48729b"],
 "section": "0216.ldr",
 "model": "examples/techniques/0216-clip-bar-ring/model.mpd",
 "model_sha256": "a11ea1a672a793bdbedff343e54386279c3f43febdb41201acfde75c0b5bb2ca",
 "parts_digest": "471a2e1cce78bc07",
 "preview": "examples/techniques/0216-clip-bar-ring/image.png",
 "source": "https://brick.camp/entry/bar-1.5L-with-clip-ring/"
}]
```
