# Round wheel from four bracket units with curved slopes

![Round wheel from four bracket units with curved slopes](image.png)

- **Need:** a smooth upright disc or wheel rim made round with curved slopes
- **How it works:** Four equal units, each a 1 x 2 - 2 x 2 down bracket on plates over a 1 x 2 brick with two 2 x 2 curved slopes on top, are turned 90 degrees to each other. The bracket's side studs plug into the underside of the neighbouring unit's 2 x 3 plate, so the four lock into a pinwheel with curved slopes all round.
- **Numbers:** 4 units at 90 degrees, 6 parts each, 24 in the ring; ring about 7 x 7 studs, 2 studs thick; slope pairs overhang the unit by one stud; wheel axis is horizontal (Z).
- **Key parts:** 44728 bracket whose side studs carry the next unit and turn the corner 90 degrees; 3021 2 x 3 plate that receives the neighbour's side studs; 3022 2 x 2 plate levelling the top beside the bracket; 30602 curved slopes that form the round outline; 3004 1 x 2 brick filling the centre of each unit
- **Mount:** The front and back faces (+Z and -Z) show no studs and the rim is smooth. The four 1 x 2 bricks fill the middle; swapping one for a brick with side studs is one way to hang the wheel.
- **Adapt:** Longer plates and more slopes per side should give a larger wheel; keep the four units identical and each side a repeat of the one before at 90 degrees.

## Place it

```json
"assets": ["../../examples/techniques/0059-bracket-slope-wheel/model.mpd"]

{"id": "bracket-slope-wheel", "ref": "0059 - bracket-slope-wheel.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 125 Spud_Orange, 15 White, 92 Nougat, 25 Orange, 4 Red, 14 Yellow. Add `"recolour": {"125": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0059 - bracket-slope-wheel.ldr` | result | Closed round wheel of four bracket units with red and yellow curved slopes. | see Mount: no free stud or underside that a host can reach |
| `0059 - wheel-unit-apart.ldr` | exploded view | One unit pulled apart: slopes, bracket with plate, 2 x 3 plate and brick. | – |

Source: [brick.camp 0059](https://brick.camp/entry/slopes-2x2-round-on-bracket-square/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0059",
 "title": "Round wheel from four bracket units with curved slopes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a smooth upright disc or wheel rim made round with curved slopes. Four equal units, each a 1 x 2 - 2 x 2 down bracket on plates over a 1 x 2 brick with two 2 x 2 curved slopes on top, are turned 90 degrees to each other. The bracket's side studs plug into the underside of the neighbouring unit's 2 x 3 plate, so the four lock into a pinwheel with curved slopes all round.",
 "aliases": ["technique:0059"],
 "families": ["technique", "rings"],
 "subjects": ["round wheel with smooth rim", "upright circle from curved slopes", "SNOT ring four directions", "porthole or round window frame", "circular emblem on a wall", "large disc 7 studs across", "studs facing four ways", "jet engine intake ring"],
 "techniques": ["polygon 4", "circle"],
 "key_parts": ["3004", "3021", "3022", "30602", "44728"],
 "section": "0059 - bracket-slope-wheel.ldr",
 "model": "examples/techniques/0059-bracket-slope-wheel/model.mpd",
 "model_sha256": "54b1f27e64f8eb3ae882963deebaf42020cda9816927ee9a519485eaed415b18",
 "parts_digest": "61199a825e94e602",
 "preview": "examples/techniques/0059-bracket-slope-wheel/image.png",
 "source": "https://brick.camp/entry/slopes-2x2-round-on-bracket-square/"
}]
```
