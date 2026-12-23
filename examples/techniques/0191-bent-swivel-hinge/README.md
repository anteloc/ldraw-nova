# Swivel hinge bent to span three studs

![Swivel hinge bent to span three studs](image.png)

- **Need:** two walls or bars meeting at an angle, ends on the grid
- **How it works:** The outermost stud socket of each half of a 1 x 4 swivel hinge locks onto a stud of a 1 x 2 plate. Because the pivot is off the stud line, bending both halves equally puts those two outer studs exactly 3 studs apart, so both ends stay on the grid.
- **Numbers:** Each half turned 36.9 degrees (3-4-5 triangle), in opposite directions; bend of 73.7 degrees, 106.3 between the halves; outer stud centres 60 LDU apart; pivot lies 10 LDU off the stud line.
- **Key parts:** 3831 hinge base half, held by one outer stud; 3830 hinge top half, turning on the base's pin; 3023b 1 x 2 plates that give the two anchor studs 60 LDU apart
- **Mount:** The plates go on any studded surface 3 studs apart centre to centre; the hinge brick then sits one plate up. Its studs on top are free but off grid except the two outer ones over the anchors.
- **Adapt:** Mirror the angles to bend the other way. Keep 60 LDU between the anchor studs for this angle; stack more hinge layers for a taller angled wall.
- **Care:** Each half is held by one stud only. The free stud of each anchor plate sits right beside the hinge edge.

## Place it

```json
"assets": ["../../examples/techniques/0191-bent-swivel-hinge/model.mpd"]

{"id": "bent-swivel-hinge", "ref": "0191 - bent-hinge.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [50, 0, 110]}}
```

Its colours: 14 Yellow, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `3958.dat` | aid | 6 x 6 plate that the anchor plates sit on. | a part: `part 3958` lists its studs and undersides |
| `0191 - bent-hinge.ldr` | result | Hinge bent symmetrically across two 1 x 2 plates. | `"on": {"socket_at": [50, 0, 110]}`; 4 undersides fit a host |

Source: [brick.camp 0191](https://brick.camp/entry/hinge-swivel-1x4-bent/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0191",
 "title": "Swivel hinge bent to span three studs",
 "kind": "technique",
 "scope": "construction",
 "lesson": "two walls or bars meeting at an angle, ends on the grid. The outermost stud socket of each half of a 1 x 4 swivel hinge locks onto a stud of a 1 x 2 plate. Because the pivot is off the stud line, bending both halves equally puts those two outer studs exactly 3 studs apart, so both ends stay on the grid.",
 "aliases": ["technique:0191"],
 "families": ["technique", "angles"],
 "subjects": ["angled wall with hinge", "bay window corner", "pointed bow or prow", "3 4 5 triangle", "37 degree angle", "hinge brick angle that fits grid", "V shaped wall"],
 "techniques": ["stud turn 37"],
 "key_parts": ["3023b", "3830", "3831"],
 "section": "0191 - bent-hinge.ldr",
 "model": "examples/techniques/0191-bent-swivel-hinge/model.mpd",
 "model_sha256": "7122d856b349fadc3b058c8b49ddc706e60e973d66f1c49bf8e041ac69b86f1d",
 "parts_digest": "6a9ca72a9911a442",
 "preview": "examples/techniques/0191-bent-swivel-hinge/image.png",
 "source": "https://brick.camp/entry/hinge-swivel-1x4-bent/"
}]
```
