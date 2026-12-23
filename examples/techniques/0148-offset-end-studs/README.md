# Offset plate puts end studs half a stud sideways

![Offset plate puts end studs half a stud sideways](image.png)

- **Need:** Connect points stepped half a stud sideways from a straight line
- **How it works:** The offset plate sits with its two middle studs on the grid of the plate below. Its two hollow end studs stick out beyond that plate and are set half a stud to one side of the middle row, so parts fixed there are off the grid.
- **Numbers:** End studs shifted 10 LDU sideways, both to the same side; they lie 20 LDU beyond the middle studs, which are 20 LDU apart. Overall about 4 x 2 studs, one brick tall. The base plate is 2 x 6.
- **Key parts:** 4590 plate with two straight middle studs and two offset hollow end studs; 3795 2x6 plate shown clear as the base
- **Mount:** Press the middle of the offset plate onto two studs across a base. The two middle studs and the two hollow end studs stay free, studs up; the base underside is free.
- **Adapt:** Use any base two studs deep, or repeat it along a wall to make a row of half-stud-shifted mounting points. The 10 LDU shift is fixed by the part.
- **Care:** The end posts hang outside a two-wide base and reach below the offset plate, so leave room there.

## Place it

```json
"assets": ["../../examples/techniques/0148-offset-end-studs/model.mpd"]

{"id": "offset-end-studs", "ref": "0148.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-50, 16, 90]}}
```

Its colours: 14 Yellow, 47 Trans_Clear. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0148.ldr` | result | Yellow offset plate mounted across a clear 2x6 plate, end studs overhanging. | `"on": {"socket_at": [-50, 16, 90]}`; 12 undersides fit a host; keep X -70 to 50, Z -48 to 28 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0148](https://brick.camp/entry/plate-1x4-offset/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0148",
 "title": "Offset plate puts end studs half a stud sideways",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Connect points stepped half a stud sideways from a straight line. The offset plate sits with its two middle studs on the grid of the plate below. Its two hollow end studs stick out beyond that plate and are set half a stud to one side of the middle row, so parts fixed there are off the grid.",
 "aliases": ["technique:0148"],
 "families": ["technique", "offsets"],
 "subjects": ["half stud sideways shift", "stepped stud line", "offset mounting points", "studs off grid at both ends", "zigzag plate", "hollow stud for a bar", "overhanging connection points"],
 "techniques": ["stud shift 10"],
 "key_parts": ["3795", "4590"],
 "section": "0148.ldr",
 "model": "examples/techniques/0148-offset-end-studs/model.mpd",
 "model_sha256": "acc8e9bbf0da9d1a7f11bd63e3a00160999335a897f850f1094b6ba0b4dea1d7",
 "parts_digest": "968d82f57c602e32",
 "preview": "examples/techniques/0148-offset-end-studs/image.png",
 "source": "https://brick.camp/entry/plate-1x4-offset/"
}]
```
