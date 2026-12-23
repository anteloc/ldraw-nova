# Stacked headlight bricks with studs facing front

![Stacked headlight bricks with studs facing front](image.png)

- **Need:** thin wall with studs facing sideways, built from 1x1 parts
- **How it works:** Each unit is an upright headlight brick, a second headlight brick pushed on its recessed side stud and lying forward, and an upside-down 1x1 plate on that brick's recessed stud. Units stack stud to socket upward, and the plate stud and front stud drop into the square back holes of neighbouring headlight bricks.
- **Numbers:** Studs tilted 90 and 180 degrees. One unit is 1 stud wide, 2 studs deep, 1 brick high. Repeat pitch 24 LDU up and 40 LDU in depth. The wall shown is 4 units high by 2 deep: 20 wide, 96 high, 80 deep.
- **Key parts:** 4070 headlight brick, used upright and lying on its side; 3024 1x1 plate, upside down under the lying brick to fill the gap and give a downward stud
- **Mount:** Upright bricks give studs up at the top; lying bricks give a column of studs facing front; inverted plates give studs down at the bottom. Attach by any of these.
- **Adapt:** Repeat units upward every 24 LDU or backward every 40 LDU; a single unit is three parts.
- **Care:** The checks do not recognise a stud in the square back hole of a headlight brick as a joint.

## Place it

```json
"assets": ["../../examples/techniques/0180-headlight-stack/model.mpd"]

{"id": "headlight-stack", "ref": "0180.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, 24, -40]}}
```

Its colours: 0 Black, 15 White, 7 Light_Grey, 4 Red, 14 Yellow, 25 Orange. Add `"recolour": {"0": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0180.ldr` | result | Wall of eight three-part units, four high and two deep; one unit is highlighted in colour. | `"on": {"socket_at": [0, 24, -40]}`; 2 undersides fit a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0180](https://brick.camp/entry/headlight-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0180",
 "title": "Stacked headlight bricks with studs facing front",
 "kind": "technique",
 "scope": "construction",
 "lesson": "thin wall with studs facing sideways, built from 1x1 parts. Each unit is an upright headlight brick, a second headlight brick pushed on its recessed side stud and lying forward, and an upside-down 1x1 plate on that brick's recessed stud. Units stack stud to socket upward, and the plate stud and front stud drop into the square back holes of neighbouring headlight bricks.",
 "aliases": ["technique:0180"],
 "families": ["technique", "directions"],
 "subjects": ["studs on the front of a wall", "sideways studs column", "headlight brick stacking", "studs facing three directions", "thin SNOT pillar", "mount tiles on a vertical face", "repeatable sideways stud strip"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["3024", "4070"],
 "section": "0180.ldr",
 "model": "examples/techniques/0180-headlight-stack/model.mpd",
 "model_sha256": "b731ef3137955c63cb96a1cef61c4e42f11cab92437fba3dc2f03e6ee95047ea",
 "parts_digest": "1bf6e6ff0016be65",
 "preview": "examples/techniques/0180-headlight-stack/image.png",
 "source": "https://brick.camp/entry/headlight-snot/"
}]
```
