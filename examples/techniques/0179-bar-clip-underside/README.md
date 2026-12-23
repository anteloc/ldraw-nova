# Studs down under a plate via bars and clips

![Studs down under a plate via bars and clips](image.png)

- **Need:** studs facing down from a small plate stack, narrow footprint
- **How it works:** Two 1.5L bars with a clip clip onto the handle of a 1x2 handle plate and hang down. A 1x1 plate with a vertical clip grips each bar, turned upside down, so its studs point down under the plate stack.
- **Numbers:** Studs turned 180 degrees. The two clip assemblies are 20 LDU apart. Handle bar and hanging bars sit 20 LDU in front of the plate centres. Plate layers at 8 LDU steps, three layers high.
- **Key parts:** 48336 1x2 plate with handle that carries the two bars; 48729b 1.5L bar with clip: clips the handle and offers a hanging bar; 4085c 1x1 plate with vertical clip, upside down on the bar; 3023b 1x2 plate under the handle plate, filling the middle layer
- **Mount:** Build the handle plate and 1x2 plate into a model by the two top studs; the two 1x1 clip plates offer studs facing down. The bars and clips stick out in front.
- **Adapt:** Use one bar and clip plate for a single downward stud; keep two of them 20 LDU apart to match adjacent studs.
- **Care:** The clip plates are held only through the bars, not by studs to the plate above.

## Place it

```json
"assets": ["../../examples/techniques/0179-bar-clip-underside/model.mpd"]

{"id": "bar-clip-underside", "ref": "0179.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-10, 16, 0], "stud_axis": "+Y"}}
```

Its colours: 4 Red, 7 Light_Grey, 14 Yellow, 25 Orange. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0179.ldr` | result | Handle plate and 1x2 plate with two inverted 1x1 clip plates hung on two vertical bars. | `"under": {"stud_at": [-10, 16, 0], "stud_axis": "+Y"}`; 2 studs fit a host; other parts reach 9 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |

Source: [brick.camp 0179](https://brick.camp/entry/bar-1.5L-with-clip-on-handle-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0179",
 "title": "Studs down under a plate via bars and clips",
 "kind": "technique",
 "scope": "construction",
 "lesson": "studs facing down from a small plate stack, narrow footprint. Two 1.5L bars with a clip clip onto the handle of a 1x2 handle plate and hang down. A 1x1 plate with a vertical clip grips each bar, turned upside down, so its studs point down under the plate stack.",
 "aliases": ["technique:0179"],
 "families": ["technique", "directions"],
 "subjects": ["upside down studs under a plate", "build downward from a plate", "small reverse direction SNOT", "clip and bar stud inversion", "studs both up and down", "handle plate hanging bars", "underside detail small footprint"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3023b", "4085c", "48336", "48729b"],
 "section": "0179.ldr",
 "model": "examples/techniques/0179-bar-clip-underside/model.mpd",
 "model_sha256": "0fba19fb33c1b2ddd82919ca359afd844d3b98d4c0652e92b0d8de540a42cbf6",
 "parts_digest": "bafcb66018ca4271",
 "preview": "examples/techniques/0179-bar-clip-underside/image.png",
 "source": "https://brick.camp/entry/bar-1.5L-with-clip-on-handle-snot/"
}]
```
