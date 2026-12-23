# 10-sided smooth ring from curved slopes hinged clip to handle

![10-sided smooth ring from curved slopes hinged clip to handle](image.png)

- **Need:** a smooth round ring or wheel rim about 15 studs across
- **How it works:** Each unit is a 4 x 2 curved slope with a handle plate and a stack of jumper plate, 1 x 2 plate and clip plate under it. The clips of one unit hold the handle bar of the next, so ten hinged units close into a circle with the curves facing outward.
- **Numbers:** 10 units, 36 degrees each; 50 parts; unit origins on a radius of about 141 LDU, 87 LDU chord between them; about 15 x 15 studs overall, 2 studs (40 LDU) thick.
- **Key parts:** 93606 curved 4 x 2 slope, forms the outer circle; 48336 handle plate under the slope, the bar that the next unit clips to; 60470a clip plate that grips the neighbour's handle bar; 3794b jumper plate, gives the half-stud offset in the inner stack; 3023b 1 x 2 spacer plate between jumper and clip plate
- **Mount:** The ring's outside is smooth curve and all studs are used inside units; no dedicated mounting point is modelled. It lies with its 2-stud thickness along one axis, stands as a wheel or lies flat as a rim.
- **Adapt:** Keep the unit as is; 10 units at 36 degrees close the circle. The source text says further rings can be attached but does not show how.
- **Care:** The checks recognise only 8 of the clip joints at the ten seams.

## Place it

```json
"assets": ["../../examples/techniques/0041-curved-slope-ring/model.mpd"]

{"id": "curved-slope-ring", "ref": "0041 - curved-slope-ring.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 25 Orange, 4 Red, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0041 - curved-slope-ring.ldr` | result | Closed flat ring of ten identical hinged units, curved faces outward. | see Mount: no free stud or underside that a host can reach |
| `0041 - curved-slope-ring-unit-exploded.ldr` | exploded view | One unit, clear slope, pulled apart in the ring centre to show the stack. | – |

Source: [brick.camp 0041](https://brick.camp/entry/slope-curved-4x2-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0041",
 "title": "10-sided smooth ring from curved slopes hinged clip to handle",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a smooth round ring or wheel rim about 15 studs across. Each unit is a 4 x 2 curved slope with a handle plate and a stack of jumper plate, 1 x 2 plate and clip plate under it. The clips of one unit hold the handle bar of the next, so ten hinged units close into a circle with the curves facing outward.",
 "aliases": ["technique:0041"],
 "families": ["technique", "rings"],
 "subjects": ["round ring", "smooth circle made of bricks", "large wheel rim", "circular window frame", "decagon ring hinged", "round hoop or portal", "curved tube or engine ring", "36 degree segments"],
 "techniques": ["polygon 10", "circle"],
 "key_parts": ["3023b", "3794b", "48336", "60470a", "93606"],
 "section": "0041 - curved-slope-ring.ldr",
 "model": "examples/techniques/0041-curved-slope-ring/model.mpd",
 "model_sha256": "281358f2eea8d9412d1ca6f0f5e20a466ad7a3044c63b4e3a01052f5746538cf",
 "parts_digest": "0c0f296df1826f4d",
 "preview": "examples/techniques/0041-curved-slope-ring/image.png",
 "source": "https://brick.camp/entry/slope-curved-4x2-ring/"
}]
```
