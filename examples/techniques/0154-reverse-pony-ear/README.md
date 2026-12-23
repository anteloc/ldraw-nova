# Plate edge wedged into the underside of an upright plate

![Plate edge wedged into the underside of an upright plate](image.png)

- **Need:** A small shelf sticking out from the back of a sideways plate
- **How it works:** The long edge of a 1x2 plate or tile slides into the hollow underside of a 2x3 plate standing on edge. It is held between the underside tubes and the outer rim, sticking out at right angles without any stud connection.
- **Numbers:** 90 degrees between the two parts. The edge sits 4 LDU into the recess and 16 LDU stands out. The shelf top is 8 LDU below the middle of the upright plate and its underside 4 LDU above the bottom edge. Assembly 60 wide, 40 high, 24 deep in LDU.
- **Key parts:** 3021 2x3 plate on edge whose underside grips the edge; 3023b 1x2 plate as a studded shelf; 3069b 1x2 tile as a smooth shelf
- **Mount:** The upright plate's studs face away from the shelf, and its back is where the shelf sits. The studded shelf's studs face up.
- **Adapt:** Swap the 1x2 plate for a 1x2 tile for a smooth ledge. The part pushed in must be one plate thick and fit inside the rim.
- **Care:** Held by friction only; the shelf edge sits inside the upright plate's hollow underside.

## Place it

```json
"assets": ["../../examples/techniques/0154-reverse-pony-ear/model.mpd"]

{"id": "reverse-pony-ear", "ref": "0154 - studded-shelf.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-55, -14, 12], "socket_axis": "-Z"}}
```

Its colours: 4 Red, 25 Orange. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0154 - studded-shelf.ldr` | result | 1x2 plate wedged into the underside of an upright 2x3 plate. | `"on": {"socket_at": [-55, -14, 12], "socket_axis": "-Z"}`; 6 undersides fit a host; other parts reach 16 LDU past it, so join through 3 stacked 1 x 1 round plates (85861) |
| `0154 - smooth-shelf.ldr` | variant | 1x2 tile wedged the same way, giving a smooth shelf. | `"on": {"socket_at": [0, -14, 70], "socket_axis": "-Z"}`; 6 undersides fit a host; other parts reach 16 LDU past it, so join through 3 stacked 1 x 1 round plates (85861) |

Source: [brick.camp 0154](https://brick.camp/entry/toples-reversed/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0154",
 "title": "Plate edge wedged into the underside of an upright plate",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A small shelf sticking out from the back of a sideways plate. The long edge of a 1x2 plate or tile slides into the hollow underside of a 2x3 plate standing on edge. It is held between the underside tubes and the outer rim, sticking out at right angles without any stud connection.",
 "aliases": ["technique:0154"],
 "families": ["technique", "directions"],
 "subjects": ["pony ear reversed", "shelf out of a wall back", "plate edge in underside", "right angle without bracket", "small ledge or step", "SNOT 90 degrees", "spoiler or fin attachment"],
 "techniques": ["stud tilt 90"],
 "key_parts": ["3021", "3023b", "3069b"],
 "section": "0154 - studded-shelf.ldr",
 "model": "examples/techniques/0154-reverse-pony-ear/model.mpd",
 "model_sha256": "47beec8e92f2fc345e89a8ed07e1382a618517f756e842cbf9dca5aa1e776c2f",
 "parts_digest": "6304b91fd6a27616",
 "preview": "examples/techniques/0154-reverse-pony-ear/image.png",
 "source": "https://brick.camp/entry/toples-reversed/"
}]
```
