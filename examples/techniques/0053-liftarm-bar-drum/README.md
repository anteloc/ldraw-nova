# Twelve-sided drum from thin liftarms on bars

![Twelve-sided drum from thin liftarms on bars](image.png)

- **Need:** open round cage or drum from short beams and rods
- **How it works:** 4L bars stand in a circle and 1 x 2 thin liftarms thread onto neighbouring pairs of them like chain links. Alternate links sit half a stud lower, so their ends overlap on each shared bar and the chain turns 30 degrees at every bar.
- **Numbers:** 12 sides, 30 degrees per bar, bars 20 LDU apart on a circle about 77 LDU across. Overall about 5 x 5 studs, 4 studs high. Link heights 0, 10, 54 and 64 LDU.
- **Key parts:** 41677 1 x 2 half-thick liftarm, one side of the polygon; 30374 4L bar, the post two neighbouring links share
- **Mount:** Bar ends stick out above and below the top and bottom links, free for clips or holes; the drum axis is vertical.
- **Adapt:** Longer bars make a taller cage; add more link rings along the bars. Keep the 20 LDU bar spacing.
- **Care:** The checks do not recognise a bar in a cross hole as a joint. The last link closes with about 1 LDU of error.

## Place it

```json
"assets": ["../../examples/techniques/0053-liftarm-bar-drum/model.mpd"]

{"id": "liftarm-bar-drum", "ref": "0053.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 25 Orange, 4 Red, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0053.ldr` | result | Twelve bars joined by upper and lower rings of overlapping liftarms. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0053](https://brick.camp/entry/liftarm-1x2thin-bar-pattern/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0053",
 "title": "Twelve-sided drum from thin liftarms on bars",
 "kind": "technique",
 "scope": "construction",
 "lesson": "open round cage or drum from short beams and rods. 4L bars stand in a circle and 1 x 2 thin liftarms thread onto neighbouring pairs of them like chain links. Alternate links sit half a stud lower, so their ends overlap on each shared bar and the chain turns 30 degrees at every bar.",
 "aliases": ["technique:0053"],
 "families": ["technique", "rings"],
 "subjects": ["round cage", "open drum", "twelve sided ring", "lattice tower section", "water tower frame", "bird cage", "cylindrical railing", "round lantern", "technic circle from straight beams"],
 "techniques": ["polygon 6", "circle"],
 "key_parts": ["30374", "41677"],
 "section": "0053.ldr",
 "model": "examples/techniques/0053-liftarm-bar-drum/model.mpd",
 "model_sha256": "9f9da52e66fd794dd1252a1b696ef28f4c387755248bd064dad97622a73a5a96",
 "parts_digest": "ec46f5c5829ced0e",
 "preview": "examples/techniques/0053-liftarm-bar-drum/image.png",
 "source": "https://brick.camp/entry/liftarm-1x2thin-bar-pattern/"
}]
```
