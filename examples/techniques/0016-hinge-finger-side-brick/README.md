# Turn a brick sideways on locking hinge fingers

![Turn a brick sideways on locking hinge fingers](image.png)

- **Need:** mount a sideways brick on the end of another, half a stud shifted
- **How it works:** The two locking fingers on the end of a hinge brick push into the hollow underside of a 1x2 brick, one on each side of its centre tube. The brick then faces sideways with its studs out from the end, standing upright or lying flat depending on which hinge brick is used.
- **Numbers:** Studs tilted 90 degrees; side stud centres shifted 10 LDU. Sideways brick is 24 LDU deep, flush against the hinge brick end. Upright version: runs from 10 above to 6 below the hinge brick height (side studs 0 and 20 below its top). Flat version: side studs 10 below the top.
- **Key parts:** 30540 hinge brick with stacked fingers, holds the upright brick; 30365 hinge brick with side by side fingers, holds the flat brick; 3004 1x2 brick pushed sideways onto the fingers
- **Mount:** The hinge brick keeps its top studs and bottom sockets; the sideways brick offers two studs facing out of the end.
- **Adapt:** Choose 30540 for a vertical stud pair or 30365 for a horizontal pair. Plates or tiles can go on the two side studs.
- **Care:** The fingers grip inside the brick underside rather than making a regular joint.

## Place it

```json
"assets": ["../../examples/techniques/0016-hinge-finger-side-brick/model.mpd"]

{"id": "hinge-finger-side-brick", "ref": "0016 - side-brick-upright.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-90, 24, -60]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0016 - side-brick-upright.ldr` | result | Hinge brick with a 1x2 brick standing on end on its fingers. | `"on": {"socket_at": [-90, 24, -60]}`; 2 undersides fit a host; other parts reach 6 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |
| `0016 - side-brick-flat.ldr` | variant | Hinge brick with a 1x2 brick lying horizontal on its fingers. | `"on": {"socket_at": [-10, 24, 0]}`; 2 undersides fit a host; keep X -10 to 46, Z -10 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `30540.dat` | aid | Bare hinge brick 30540 showing its stacked fingers. | a part: `part 30540` lists its studs and undersides |
| `30365.dat` | aid | Bare hinge brick 30365 showing its side by side fingers. | a part: `part 30365` lists its studs and undersides |

Source: [brick.camp 0016](https://brick.camp/entry/gsnot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0016",
 "title": "Turn a brick sideways on locking hinge fingers",
 "kind": "technique",
 "scope": "construction",
 "lesson": "mount a sideways brick on the end of another, half a stud shifted. The two locking fingers on the end of a hinge brick push into the hollow underside of a 1x2 brick, one on each side of its centre tube. The brick then faces sideways with its studs out from the end, standing upright or lying flat depending on which hinge brick is used.",
 "aliases": ["technique:0016"],
 "families": ["technique", "directions"],
 "subjects": ["studs facing out the end of a brick", "sideways brick without bracket", "half stud offset sideways", "GSNOT Gary McIntire", "hinge fingers into brick underside", "vertical stud pair on a wall end", "headlight or vent on a front face"],
 "techniques": ["stud tilt 90", "stud shift 10"],
 "key_parts": ["3004", "30365", "30540"],
 "section": "0016 - side-brick-upright.ldr",
 "model": "examples/techniques/0016-hinge-finger-side-brick/model.mpd",
 "model_sha256": "997c6f05db4711e09f45c506753ac04a9ee5459ba6c674b981f096c20f6d004e",
 "parts_digest": "576cf0a3e4dc0a87",
 "preview": "examples/techniques/0016-hinge-finger-side-brick/image.png",
 "source": "https://brick.camp/entry/gsnot/"
}]
```
