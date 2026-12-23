# 180 degree stud flip with clip and handle

![180 degree stud flip with clip and handle](image.png)

- **Need:** studs up and down on both sides within a 1 x 3 space
- **How it works:** A brick with handle holds a bar beside it; two round open-stud plates fit on the bar ends, one upright and one inverted. An upside-down brick with clip grips the bar between them, giving downward studs.
- **Numbers:** 180 degree stud reversal; 60 LDU wide (3 studs), 20 deep, 24 tall (1 brick). Two studs up, two down.
- **Key parts:** 2921 brick with handle that supplies the bar; 60475b inverted brick with clip gripping the bar; 85861 round plates sleeved on the bar ends, one each way
- **Mount:** Yellow brick and top plate offer studs up; orange brick and lower plate offer studs down; the undersides of the upright parts are free. Up is -Y.
- **Adapt:** Use it between an upright and an inverted section; keep the clip in the 8 LDU space between the two round plates.
- **Care:** The clip can rotate on the bar, so fix the angle with a neighbouring part.

## Place it

```json
"assets": ["../../examples/techniques/0117-clip-handle-flip/model.mpd"]

{"id": "clip-handle-flip", "ref": "0117 - clip-handle-flip.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [70, 24, 60]}}
```

Its colours: 15 White, 14 Yellow, 25 Orange. Add `"recolour": {"15": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0117 - clip-handle-flip.ldr` | result | Assembled reversal: handle brick, two round plates on the bar, inverted clip brick. | `"on": {"socket_at": [70, 24, 60]}`; 1 underside fits a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0117 - clip-handle-flip-exploded.ldr` | exploded view | The same four parts pulled apart. | – |

Source: [brick.camp 0117](https://brick.camp/entry/brick-clip-handle-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0117",
 "title": "180 degree stud flip with clip and handle",
 "kind": "technique",
 "scope": "construction",
 "lesson": "studs up and down on both sides within a 1 x 3 space. A brick with handle holds a bar beside it; two round open-stud plates fit on the bar ends, one upright and one inverted. An upside-down brick with clip grips the bar between them, giving downward studs.",
 "aliases": ["technique:0117"],
 "families": ["technique", "directions"],
 "subjects": ["upside down studs", "reverse build direction", "180 degree SNOT", "studs on top and bottom", "inverted brick connection", "symmetric flip in 1x3", "build downwards"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["2921", "60475b", "85861"],
 "section": "0117 - clip-handle-flip.ldr",
 "model": "examples/techniques/0117-clip-handle-flip/model.mpd",
 "model_sha256": "31641ddb5f3148bf6aee3c55fb53b710b3092dfdf9d8c4d3a5a64e110d0a9c69",
 "parts_digest": "ab2f510a98cf1fe6",
 "preview": "examples/techniques/0117-clip-handle-flip/image.png",
 "source": "https://brick.camp/entry/brick-clip-handle-snot/"
}]
```
