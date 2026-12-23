# Two wedge plates angled 28 degrees by one plate

![Two wedge plates angled 28 degrees by one plate](image.png)

- **Need:** two wings spread at a shallow angle from a small joint
- **How it works:** A left and a right 2 x 4 wedge plate lie with their slanted edges against each other. A 1 x 2 plate puts one stud into the underside of each, so each wing pivots on a single stud and settles 14 degrees off the plate's axis.
- **Numbers:** 28 degrees between the wedges, 14 each. Plate studs 20 LDU apart. About 4 x 4 studs, 2 plates thick.
- **Key parts:** 41770a left wedge plate 2 x 4; 41769a right wedge plate 2 x 4; 3023b 1 x 2 plate bridging the two with one stud each
- **Mount:** Shown studs down, plate on the wedge undersides; turn it over to have the wedge studs up. The bridging plate's other face is free for attaching.
- **Adapt:** Use other mirrored wedge pairs for other angles; the angle is twice the taper of one wedge. Keep the two edges butted together.
- **Care:** The fit is not an ordinary square stud seat: each wing is turned on one stud.

## Place it

```json
"assets": ["../../examples/techniques/0215-angled-wedge-pair/model.mpd"]

{"id": "angled-wedge-pair", "ref": "0215.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [10.038, -20.004, -4.233], "socket_axis": "-Y"}}
```

Its colours: 4 Red, 15 White. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0215.ldr` | result | Mirrored wedge plates held at an angle by one bridging plate. | `"on": {"socket_at": [10.038, -20.004, -4.233], "socket_axis": "-Y"}`; 2 undersides fit a host |

Source: [brick.camp 0215](https://brick.camp/entry/wedge-plates-4x2-connected-with-1x2-plate/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0215",
 "title": "Two wedge plates angled 28 degrees by one plate",
 "kind": "technique",
 "scope": "construction",
 "lesson": "two wings spread at a shallow angle from a small joint. A left and a right 2 x 4 wedge plate lie with their slanted edges against each other. A 1 x 2 plate puts one stud into the underside of each, so each wing pivots on a single stud and settles 14 degrees off the plate's axis.",
 "aliases": ["technique:0215"],
 "families": ["technique", "angles"],
 "subjects": ["shallow angle", "V shape wings", "angled hull", "aircraft wing sweep", "engine cowling", "arrow shaped plate", "angle with wedge plates"],
 "techniques": ["stud turn 28"],
 "key_parts": ["3023b", "41769a", "41770a"],
 "section": "0215.ldr",
 "model": "examples/techniques/0215-angled-wedge-pair/model.mpd",
 "model_sha256": "442cfc107c669b58ede613a31005c0fa20c5003f5cff3b0bc7578025d63c4a74",
 "parts_digest": "9e3671d73028ccd2",
 "preview": "examples/techniques/0215-angled-wedge-pair/image.png",
 "source": "https://brick.camp/entry/wedge-plates-4x2-connected-with-1x2-plate/"
}]
```
