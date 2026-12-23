# Four upright bars in a square from angled plates

![Four upright bars in a square from angled plates](image.png)

- **Need:** four bar connection points close together, or a tiny table frame
- **How it works:** Four 1 x 2 plates with a side bar stand on edge in a pinwheel, each turned 90 degrees from the next. Their bent bars rise from the top edges and fold inward, so together they draw a small square.
- **Numbers:** 4 sides, 90 degrees apart; footprint 64 x 64 LDU, about 2 studs tall; plate origins 12 LDU out from the centre and 8 LDU to the side.
- **Key parts:** 88072 plate on edge carrying one bent bar that forms one side of the square
- **Mount:** Undersides of the four standing plates face outward and studs face the centre; a stud of each plate shows past its neighbour. The bars on top accept clips.
- **Adapt:** Alternate two colours or use one; use it as a radial hub, keeping the 90 degree turn and the 12 and 8 LDU offsets.
- **Care:** The four plates only touch each other; they need clips or a surrounding build to hold them in place.

## Place it

```json
"assets": ["../../examples/techniques/0217-vertical-bar-square/model.mpd"]

{"id": "vertical-bar-square", "ref": "0217.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0217.ldr` | result | Four standing bar plates in a pinwheel whose bars form a square on top. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0217](https://brick.camp/entry/plate-1x2-with-vertical-bar-square/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0217",
 "title": "Four upright bars in a square from angled plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "four bar connection points close together, or a tiny table frame. Four 1 x 2 plates with a side bar stand on edge in a pinwheel, each turned 90 degrees from the next. Their bent bars rise from the top edges and fold inward, so together they draw a small square.",
 "aliases": ["technique:0217"],
 "families": ["technique", "rings"],
 "subjects": ["square of bars", "four clip points in one place", "miniature table", "radial clip hub", "pinwheel of plates", "small square handrail", "lantern top frame", "four way connector"],
 "techniques": ["polygon 4"],
 "key_parts": ["88072"],
 "section": "0217.ldr",
 "model": "examples/techniques/0217-vertical-bar-square/model.mpd",
 "model_sha256": "f60ad457d1aeb4710d7c88ddc74f02f390db9d2f21986180fa69c5c1fa6ea106",
 "parts_digest": "015b83ab3046c4d8",
 "preview": "examples/techniques/0217-vertical-bar-square/image.png",
 "source": "https://brick.camp/entry/plate-1x2-with-vertical-bar-square/"
}]
```
