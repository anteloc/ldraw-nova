# Lock a 40 degree wall bend with locking hinges

![Lock a 40 degree wall bend with locking hinges](image.png)

- **Need:** A sturdy wall corner fixed at about 40 degrees
- **How it works:** Two 1x4 bricks with side studs are each sandwiched between the halves of 1x4 swivel hinge plates, one above and one below. A 1x2 locking hinge plate sits on the side studs of each brick next to the pivot, and their fingers interlock. This second hinge axis lies beside the swivel axis, so the pair braces the bend.
- **Numbers:** Bend 40 degrees from straight (140 degrees between the walls). Each arm is a 4 stud brick, 80 LDU. Height 40 LDU (a brick and two plates) plus studs. About 8 by 5 studs overall.
- **Key parts:** 30414 1x4 brick with side studs; one arm of the wall, carries a locking hinge; 2429 swivel hinge plate base, above and below one arm; 2430 swivel hinge plate top, above and below the other arm; 44301a locking hinge plate with single finger on one arm; 44302a locking hinge plate with dual finger on the other arm
- **Mount:** Studs up on the hinge plates and the outer ends of the bricks; undersides below join a base. Two side studs on the outer half of each brick face out on the convex side and are free.
- **Adapt:** Extend either arm with more bricks from its outer end. Stack further layers above. Keep the hinge pivot and the locking hinge positions as they are; the angle depends on them.
- **Care:** The angle is slightly under the 45 degree click of the locking hinges, so the joint is under a little stress. Clip and handle 2x1 plates can replace the locking hinges.

## Place it

```json
"assets": ["../../examples/techniques/0171-locked-angle-wall/model.mpd"]

{"id": "locked-angle-wall", "ref": "0171.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-30.183, 28, 74.679]}}
```

Its colours: 25 Orange, 14 Yellow, 7 Light_Grey. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0171.ldr` | result | Two brick arms bent 40 degrees, held by swivel hinges top and bottom and locking hinges on the side. | `"on": {"socket_at": [-30.183, 28, 74.679]}`; 2 undersides fit a host; keep X -42 to 11, Z -74 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0171](https://brick.camp/entry/hinge-1x2-locking-between-hinge-1x4-angle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0171",
 "title": "Lock a 40 degree wall bend with locking hinges",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A sturdy wall corner fixed at about 40 degrees. Two 1x4 bricks with side studs are each sandwiched between the halves of 1x4 swivel hinge plates, one above and one below. A 1x2 locking hinge plate sits on the side studs of each brick next to the pivot, and their fingers interlock. This second hinge axis lies beside the swivel axis, so the pair braces the bend.",
 "aliases": ["technique:0171"],
 "families": ["technique", "angles"],
 "subjects": ["angled wall", "bent wall 40 degrees", "sturdy hinge corner", "wall turn not 90 degrees", "locked hinge angle", "polygon building wall", "ship hull bend", "castle wall angle", "near 45 degree corner"],
 "techniques": ["stud tilt 40", "stud turn 40"],
 "key_parts": ["2429", "2430", "30414", "44301a", "44302a"],
 "section": "0171.ldr",
 "model": "examples/techniques/0171-locked-angle-wall/model.mpd",
 "model_sha256": "3aa4786b317ad375823590f5f01da3be1152e4190b8d1df196e297484a732768",
 "parts_digest": "c30b7446fe316ea2",
 "preview": "examples/techniques/0171-locked-angle-wall/image.png",
 "source": "https://brick.camp/entry/hinge-1x2-locking-between-hinge-1x4-angle/"
}]
```
