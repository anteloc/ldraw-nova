# Small cube with four studs on all six faces

![Small cube with four studs on all six faces](image.png)

- **Need:** a small cube with studs on every one of its six faces
- **How it works:** A 2x2 core is one brick high, with two clip plates gripping the bar handle of a 1x1 handle brick so that studs point both up and down. Two down brackets cover the top and two the bottom, locking on those studs. Top flanges hang down two opposite sides and bottom flanges rise up the other two, giving studs on all four walls.
- **Numbers:** Studs tilted 0, 90 and 180 degrees; 4 studs on each of 6 faces. Core 40 x 40 x 24 LDU; with the two bracket layers 40 high. Listed size 3 x 3 x 2 studs. 10 parts in the finished cube.
- **Key parts:** 2921 1x1 brick with bar handle that both clip plates grip; 4085b clip plates, one studs up and one studs down, gripping the handle; 3023b 1x2 plate, studs down, joining the lower clip plate and lower 1x1 plate; 3024 1x1 plates filling the second column; 44728 1x2-2x2 brackets forming top, bottom and four side faces
- **Mount:** Every face has 2 x 2 free studs and no face is a plain socket face, so attach parts by their undersides onto any face.
- **Adapt:** Plates or tiles can go on any face. The core must stay 40 x 40 x 24 so the bracket flanges close around it.
- **Care:** The upper clip plate is held only by its clip on the handle and by the top bracket.

## Place it

```json
"assets": ["../../examples/techniques/0013-six-face-stud-cube/model.mpd"]

{"id": "six-face-stud-cube", "ref": "0013 - six-face-stud-cube.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [103, -8, 103]}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0013 - cube-core.ldr` | exploded view | Core pulled apart; the upper clip plate is left out of this picture. | – |
| `0013 - cube-core-assembled.ldr` | other view | Assembled core with studs both up and down, before the brackets. | – |
| `0013 - cube-exploded.ldr` | exploded view | Core with top and bottom bracket pairs pulled away. | – |
| `0013 - six-face-stud-cube.ldr` | result | Closed cube with studs on all six faces. | `"under": {"stud_at": [103, -8, 103]}`; 4 studs fit a host |

Source: [brick.camp 0013](https://brick.camp/entry/clip-handle-snot-cube-with-brackets/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0013",
 "title": "Small cube with four studs on all six faces",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small cube with studs on every one of its six faces. A 2x2 core is one brick high, with two clip plates gripping the bar handle of a 1x1 handle brick so that studs point both up and down. Two down brackets cover the top and two the bottom, locking on those studs. Top flanges hang down two opposite sides and bottom flanges rise up the other two, giving studs on all four walls.",
 "aliases": ["technique:0013"],
 "families": ["technique", "solids"],
 "subjects": ["cube with studs on all sides", "studs in six directions", "SNOT cube with brackets", "small square core for sideways building", "build outward from every face", "dice shape studded block", "hub with studs all around", "compact all direction studs"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["2921", "3023b", "3024", "4085b", "44728"],
 "section": "0013 - six-face-stud-cube.ldr",
 "model": "examples/techniques/0013-six-face-stud-cube/model.mpd",
 "model_sha256": "325daa21ce024197bd7aef21f418aedc7d1e1a00c820932f28aa7ec2a0d402de",
 "parts_digest": "c2ed0da5579a1687",
 "preview": "examples/techniques/0013-six-face-stud-cube/image.png",
 "source": "https://brick.camp/entry/clip-handle-snot-cube-with-brackets/"
}]
```
