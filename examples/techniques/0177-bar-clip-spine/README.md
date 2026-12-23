# Flexible spine chain of 1.5L bar clips

![Flexible spine chain of 1.5L bar clips](image.png)

- **Need:** A bendable spine, tail, chain or tentacle
- **How it works:** Each bar with clip snaps its clip onto the bar of the next one, with every other part turned 90 degrees. Every bar and clip joint can swivel, so the chain flexes.
- **Numbers:** 32 parts in one chain, alternating parts 90 degrees apart (45 degrees either side of upright). About 10.6 LDU per part, about 330 LDU long as shown.
- **Key parts:** 48729b bar 1.5L with clip; its clip holds the next part's bar
- **Mount:** One end has a free clip and the other a free bar; attach the chain by gripping that bar with a clip or putting a bar in the free clip.
- **Adapt:** Add or remove parts to set the length at about 10.6 LDU each. Keep the alternating turn for the spine look.
- **Care:** The chain is quite flexible.

## Place it

```json
"assets": ["../../examples/techniques/0177-bar-clip-spine/model.mpd"]

{"id": "bar-clip-spine", "ref": "0177.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 72 Dark_Bluish_Grey, 14 Yellow. Add `"recolour": {"72": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0177.ldr` | result | Long zigzag chain of 32 clip bars; one yellow part marks the repeated unit. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0177](https://brick.camp/entry/bar-1.5L-with-clip-chain/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0177",
 "title": "Flexible spine chain of 1.5L bar clips",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A bendable spine, tail, chain or tentacle. Each bar with clip snaps its clip onto the bar of the next one, with every other part turned 90 degrees. Every bar and clip joint can swivel, so the chain flexes.",
 "aliases": ["technique:0177"],
 "families": ["technique", "mechanisms"],
 "subjects": ["flexible spine", "dinosaur tail", "vertebrae", "tentacle", "bendable neck", "chain links", "skeleton backbone", "cable hose look", "robot spine"],
 "techniques": [],
 "key_parts": ["48729b"],
 "section": "0177.ldr",
 "model": "examples/techniques/0177-bar-clip-spine/model.mpd",
 "model_sha256": "99105d6e45698f0566a883f56d2355df51894f81a136f90a2e1aa4351f597891",
 "parts_digest": "a9ae740b4c3566af",
 "preview": "examples/techniques/0177-bar-clip-spine/image.png",
 "source": "https://brick.camp/entry/bar-1.5L-with-clip-chain/"
}]
```
