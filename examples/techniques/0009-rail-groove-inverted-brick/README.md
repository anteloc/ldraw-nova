# Slide a grooved brick upside down onto door rails

![Slide a grooved brick upside down onto door rails](image.png)

- **Need:** I need an inverted brick flush beside plates with no offset
- **How it works:** Two 1x2 door rail plates, sandwiched between 1x4 plates, offer a rail on the side. The groove of an upside-down 1x4 grooved brick slides onto it, so its studs point down, flush with the plate stack.
- **Numbers:** Studs tilted 180 deg. Stack of three plates = 24 LDU, same as the brick. 4 studs long (80 LDU), 2 studs deep, brick and plates 20 LDU apart. 5 parts. No height offset.
- **Key parts:** 2653 1x4 brick with groove, inverted, slides on the rail; 32028 1x2 plate with door rail, two end to end; 3710 1x4 plates above and below the rail plates
- **Mount:** -Y is up. Studs of the top 1x4 plate face up, studs of the grooved brick face down and the bottom plate underside is free.
- **Adapt:** Lengthen with more rail plates and a longer stack; the brick can be slid along the rail to shift it.
- **Care:** The brick is held only by the groove on the rail and can slide along it.

## Place it

```json
"assets": ["../../examples/techniques/0009-rail-groove-inverted-brick/model.mpd"]

{"id": "rail-groove-inverted-brick", "ref": "0009 - slider-snot.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-20, 8, -10]}}
```

Its colours: 4 Red, 25 Orange, 14 Yellow. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0009 - slider-snot.ldr` | result | Rail plate sandwich with the inverted grooved brick slid on. | `"on": {"socket_at": [-20, 8, -10]}`; 4 undersides fit a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0009 - slider-snot-exploded.ldr` | exploded view | The same parts pulled apart to show groove and rails. | – |

Source: [brick.camp 0009](https://brick.camp/entry/brick-1x4-groove-inverted-doorrail/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0009",
 "title": "Slide a grooved brick upside down onto door rails",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I need an inverted brick flush beside plates with no offset. Two 1x2 door rail plates, sandwiched between 1x4 plates, offer a rail on the side. The groove of an upside-down 1x4 grooved brick slides onto it, so its studs point down, flush with the plate stack.",
 "aliases": ["technique:0009"],
 "families": ["technique", "directions"],
 "subjects": ["studs up and down in one brick height", "upside down brick next to plates", "SNOT 180 no offset", "sliding rail joint", "invert studs for underside", "slotted SNOT", "reverse stud direction", "sliding drawer or door"],
 "techniques": ["stud tilt 180", "stud shift"],
 "key_parts": ["2653", "32028", "3710"],
 "section": "0009 - slider-snot.ldr",
 "model": "examples/techniques/0009-rail-groove-inverted-brick/model.mpd",
 "model_sha256": "970eed2518490cb7e45424979ab8bb38bc76f31faf3db98aabe2671b2bb9d00d",
 "parts_digest": "0de936eac95bdb81",
 "preview": "examples/techniques/0009-rail-groove-inverted-brick/image.png",
 "source": "https://brick.camp/entry/brick-1x4-groove-inverted-doorrail/"
}]
```
