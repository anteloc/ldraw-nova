# Interlock an upside-down frame turned 90 degrees

![Interlock an upside-down frame turned 90 degrees](image.png)

- **Need:** small block with studs up and down, no special SNOT bricks
- **How it works:** One half is a window frame of two 2x4 plates held apart by two 1x2 bricks. A third 2x4 plate passes through it upside down and turned 90 degrees, and parts added to both its faces at its ends trap it; two tiles or stud-free plate centres let the middle faces meet.
- **Numbers:** Turned 90 degrees and flipped 180 degrees. Brick version: 80 x 80 LDU (4 x 4 studs), body 40 LDU (5 plates). Plate version: 80 x 80 LDU, body 24 LDU (1 brick).
- **Key parts:** 3020 2x4 plates forming the frame and the crossing layer; 3068b back to back tiles where the two halves meet; 3004 1x2 bricks spacing the frame and capping the crossing plate; 3023b 1x2 plates capping or spacing the crossing halves; 92593 1x4 plate with end studs only, so crossing layers meet without tiles
- **Mount:** Studs of the upright half face up and the studs of the crossing half's lower end parts face down; both can carry more building.
- **Adapt:** Lengthen the plates and keep the halves at 90 degrees; the crossing part must be assembled through the frame and then capped.
- **Care:** The two halves share no stud joint; they are only trapped by each other, so build the crossing half in place.

## Place it

```json
"assets": ["../../examples/techniques/0027-turned-interlocked-frames/model.mpd"]

{"id": "turned-interlocked-frames", "ref": "0027 - turned-frames-brick.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [50, -184, -10]}}
```

Its colours: 14 Yellow, 4 Red, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0027 - turned-frames-brick.ldr` | result | Brick version: two interlocked halves with tiles between them. | `"on": {"socket_at": [50, -184, -10]}`; 8 undersides fit a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0027 - turned-frames-brick-exploded.ldr` | exploded view | The brick version pulled apart into layers. | – |
| `0027 - turned-frames-plate.ldr` | variant | Flatter version using 1x4 two-stud plates and 1x2 plates, one brick high. | `"on": {"socket_at": [170, -192, 110]}`; 8 undersides fit a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0027 - turned-frames-plate-exploded.ldr` | exploded view | The plate version pulled apart into layers. | – |

Source: [brick.camp 0027](https://brick.camp/entry/tile-turned-in-plate-frame/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0027",
 "title": "Interlock an upside-down frame turned 90 degrees",
 "kind": "technique",
 "scope": "construction",
 "lesson": "small block with studs up and down, no special SNOT bricks. One half is a window frame of two 2x4 plates held apart by two 1x2 bricks. A third 2x4 plate passes through it upside down and turned 90 degrees, and parts added to both its faces at its ends trap it; two tiles or stud-free plate centres let the middle faces meet.",
 "aliases": ["technique:0027"],
 "families": ["technique", "directions"],
 "subjects": ["studs up and down block", "invert stud direction with basic plates", "turn layer 90 degrees", "interlocking frames puzzle", "locked core without clips", "upside down building base", "cross shaped junction block", "chain link lego pieces"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3004", "3020", "3023b", "3068b", "92593"],
 "section": "0027 - turned-frames-brick.ldr",
 "model": "examples/techniques/0027-turned-interlocked-frames/model.mpd",
 "model_sha256": "0b798c2067a5487adc909f47352ef5e8711ab2b72b7fd66c2223f2f120eea21d",
 "parts_digest": "f6061265e8e56eba",
 "preview": "examples/techniques/0027-turned-interlocked-frames/image.png",
 "source": "https://brick.camp/entry/tile-turned-in-plate-frame/"
}]
```
