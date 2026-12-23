# Stack two brackets to get studs up, down, sideways

![Stack two brackets to get studs up, down, sideways](image.png)

- **Need:** I need studs facing down and sideways within one brick height
- **How it works:** One 1x2-1x4 bracket stands normally; a second is turned a quarter so its 1x4 flange lies flat at the bottom, facing down. A 1x2 plate between their upright faces joins them stud to underside, and 1x4 plates support the back.
- **Numbers:** Studs tilted 90 and 180 deg. 24 LDU high (1 brick), three plate layers at the back. 1x4 width (80 LDU). 5 parts.
- **Key parts:** 2436a 1x2-1x4 bracket, used twice at right angles; 3023b 1x2 plate spacer between the two upright faces; 3710 1x4 plates that carry the upper bracket and level the back
- **Mount:** -Y is up. Free studs on the top, side studs on the front faces toward -Z and studs facing down from the turned flange. The bottom plate's underside is free.
- **Adapt:** Repeat side by side for a longer strip; the three rear plate layers must equal one brick so both brackets line up.

## Place it

```json
"assets": ["../../examples/techniques/0005-double-bracket-stack/model.mpd"]

{"id": "double-bracket-stack", "ref": "0005 - double-bracket.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, -24, -20]}}
```

Its colours: 14 Yellow, 25 Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0005 - double-bracket.ldr` | result | Two brackets and three plates forming a 1x4 block with studs several ways. | `"on": {"socket_at": [-10, -24, -20]}`; 4 undersides fit a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0005 - double-bracket-exploded.ldr` | exploded view | The same five parts pulled apart to show the order. | – |

Source: [brick.camp 0005](https://brick.camp/entry/bracket-on-bracket/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0005",
 "title": "Stack two brackets to get studs up, down, sideways",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I need studs facing down and sideways within one brick height. One 1x2-1x4 bracket stands normally; a second is turned a quarter so its 1x4 flange lies flat at the bottom, facing down. A 1x2 plate between their upright faces joins them stud to underside, and 1x4 plates support the back.",
 "aliases": ["technique:0005"],
 "families": ["technique", "directions"],
 "subjects": ["SNOT 180", "studs up and down", "reverse stud direction", "upside down plate under wall", "bracket on bracket", "one brick high stud reversal", "studs on underside", "side and bottom studs"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["2436a", "3023b", "3710"],
 "section": "0005 - double-bracket.ldr",
 "model": "examples/techniques/0005-double-bracket-stack/model.mpd",
 "model_sha256": "90eadd728468a53e02fa5462a4e7c044e5abf621d43dafadf6edbfd557074da8",
 "parts_digest": "b3cc88a7b8087336",
 "preview": "examples/techniques/0005-double-bracket-stack/image.png",
 "source": "https://brick.camp/entry/bracket-on-bracket/"
}]
```
