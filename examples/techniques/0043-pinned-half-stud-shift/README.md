# Half-stud shift by pinning Technic bricks side by side

![Half-stud shift by pinning Technic bricks side by side](image.png)

- **Need:** fix one brick half a stud sideways against another
- **How it works:** A friction pin runs through the side holes of two Technic bricks placed one behind the other. The 1 x 4 has holes between its studs while the 1 x 1 and 1 x 2 bricks have holes under their studs, so lining up the holes moves the studs by half a stud.
- **Numbers:** 10 LDU sideways shift; two bricks deep (2 studs, 40 LDU), 1 brick high; pin spans 40 LDU.
- **Key parts:** 3701 1 x 4 Technic brick, holes between studs; 6541 1 x 1 Technic brick, hole under its stud; 32000 1 x 2 Technic brick with holes under its studs; 4459 friction pin joining the two layers
- **Mount:** All top studs and the undersides of both bricks are free, studs up; unused side holes stay open.
- **Adapt:** Any Technic brick with holes under the studs can be pinned to one with holes between studs. Use two pins to stop rotation.
- **Care:** With one pin the small brick can rotate about it. The model uses pin 4459; the current pin is 2780.

## Place it

```json
"assets": ["../../examples/techniques/0043-pinned-half-stud-shift/model.mpd"]

{"id": "pinned-half-stud-shift", "ref": "0043 - pinned-shift-1x1.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-80, 24, -50]}}
```

Its colours: 25 Orange, 4 Red, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0043 - pinned-shift-1x1.ldr` | result | 1 x 1 Technic brick pinned in front of a 1 x 4, shifted half a stud. | `"on": {"socket_at": [-80, 24, -50]}`; 4 undersides fit a host; keep X -30 to 50, Z -30 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0043 - pinned-shift-1x2.ldr` | variant | 1 x 2 Technic brick on two pins in front of a 1 x 4, shifted half a stud. | `"on": {"socket_at": [-10, 24, 20]}`; 4 undersides fit a host; keep X -30 to 50, Z -30 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0043 - pinned-shift-exploded.ldr` | exploded view | 1 x 1 brick, pin and 1 x 4 pulled apart. | – |

Source: [brick.camp 0043](https://brick.camp/entry/technic-bricks-pinned-shifted/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0043",
 "title": "Half-stud shift by pinning Technic bricks side by side",
 "kind": "technique",
 "scope": "construction",
 "lesson": "fix one brick half a stud sideways against another. A friction pin runs through the side holes of two Technic bricks placed one behind the other. The 1 x 4 has holes between its studs while the 1 x 1 and 1 x 2 bricks have holes under their studs, so lining up the holes moves the studs by half a stud.",
 "aliases": ["technique:0043"],
 "families": ["technique", "offsets"],
 "subjects": ["half stud offset", "shift brick sideways 10", "centre a brick on a wall", "off grid stepped wall", "two layers staggered half a stud", "pinned wall detail", "Technic half stud"],
 "techniques": ["stud shift 10"],
 "key_parts": ["32000", "3701", "4459", "6541"],
 "section": "0043 - pinned-shift-1x1.ldr",
 "model": "examples/techniques/0043-pinned-half-stud-shift/model.mpd",
 "model_sha256": "7d2ad83636bac3223181851a30392a0ca88a8f873e2e8b6d6cc675259eceabbe",
 "parts_digest": "dcb50569341aea21",
 "preview": "examples/techniques/0043-pinned-half-stud-shift/image.png",
 "source": "https://brick.camp/entry/technic-bricks-pinned-shifted/"
}]
```
