# Plates studded into a Technic beam from both sides

![Plates studded into a Technic beam from both sides](image.png)

- **Need:** Sockets facing both up and down in one thin stack
- **How it works:** A short Technic beam with vertical holes has a plate above turned upside down and a plate below the right way up. Both plates push their studs into the beam's holes from opposite sides, so both outer faces are undersides.
- **Numbers:** Studs tilted 180 degrees. Stack 36 high (plate 8 + beam 20 + plate 8). Shown 1, 2 and 3 studs long (20, 40, 60).
- **Key parts:** 18654 one-hole beam for the 1 x 1 version; 43857 two-hole beam for the 1 x 2 version; 32523 three-hole beam for the 1 x 3 version; 3023b 1 x 2 plates studded into the beam from top and bottom; 3623 1 x 3 plates of the longest version; 3024 1 x 1 plates of the shortest version
- **Mount:** Both outer faces are open undersides: the bottom sits on studs and the top accepts studs from a section built downward or from above.
- **Adapt:** Use any beam length with matching plate length, one plate on each face. The 36 height stays.

## Place it

```json
"assets": ["../../examples/techniques/0077-beam-snot-reverser/model.mpd"]

{"id": "beam-snot-reverser", "ref": "0077 - beam-snot-reverser.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-1, 36, -10]}}
```

Its colours: 57 Trans_Orange, 14 Yellow. Add `"recolour": {"57": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0077 - beam-snot-reverser.ldr` | result | Two-hole beam with a 1 x 2 plate studded into it from above and below. | `"on": {"socket_at": [-1, 36, -10]}`; 2 undersides fit a host |
| `0077 - beam-snot-reverser-long.ldr` | variant | Three-hole beam with 1 x 3 plates, 60 long. | `"on": {"socket_at": [40, 10, 59]}`; 3 undersides fit a host |
| `0077 - beam-snot-reverser-single.ldr` | variant | One-hole beam with 1 x 1 plates, 20 long. | `"on": {"socket_at": [-1, -22, 0]}`; 1 underside fits a host |

Source: [brick.camp 0077](https://brick.camp/entry/technic-beam-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0077",
 "title": "Plates studded into a Technic beam from both sides",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Sockets facing both up and down in one thin stack. A short Technic beam with vertical holes has a plate above turned upside down and a plate below the right way up. Both plates push their studs into the beam's holes from opposite sides, so both outer faces are undersides.",
 "aliases": ["technique:0077"],
 "families": ["technique", "directions"],
 "subjects": ["reverse stud direction", "underside on both sides", "stud reversal converter", "double socket block", "join two builds bottom to bottom", "upside down section connector", "plate into Technic hole"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["18654", "3023b", "3024", "32523", "3623", "43857"],
 "section": "0077 - beam-snot-reverser.ldr",
 "model": "examples/techniques/0077-beam-snot-reverser/model.mpd",
 "model_sha256": "9c8fe396f45cc5fcf2bd835d8866a5a01233f9dc09d4346d611ced422a5a1cba",
 "parts_digest": "12741236391f6728",
 "preview": "examples/techniques/0077-beam-snot-reverser/image.png",
 "source": "https://brick.camp/entry/technic-beam-snot/"
}]
```
