# Huge round wall from 1 x 2 bricks

![Huge round wall from 1 x 2 bricks](image.png)

- **Need:** Smooth circular wall or ring built from ordinary small bricks
- **How it works:** 1 x 2 bricks are laid end to end in a circle, each turned 6 degrees from the last, inner corners meeting and a thin wedge gap outside. Courses are shifted half a brick so studs hold each brick to the two below, bending slightly to follow the curve.
- **Numbers:** 60 bricks per course, 6 degrees per brick, 4 courses, 240 bricks; brick centres on radius 392 LDU; inner radius about 382, outer about 402 (about 40 studs across); 96 LDU high; course shift 3 degrees; outer gap about 2 LDU.
- **Key parts:** 3004 every element of the wall; its short length and stud play let the wall bend
- **Mount:** Bottom course has free undersides and the top course free studs; both lie on a circle off the stud grid, so anchor only a few bricks to a base.
- **Adapt:** Add or remove courses freely. More bricks per course make a larger, gentler circle (turn 360 / count degrees, inner radius about 6.4 LDU x count); fewer bricks strain the studs more.
- **Care:** Stressed build: stud positions between courses do not line up exactly and the parts are under tension.

## Place it

```json
"assets": ["../../examples/techniques/0137-brick-bent-circle-wall/model.mpd"]

{"id": "brick-bent-circle-wall", "ref": "0137.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 24, 30]}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0137.ldr` | result | Four-course circular wall of 240 bricks in running bond. | `"on": {"socket_at": [-10, 24, 30]}`; 2 undersides fit a host; keep X -392 to 414, Z -794 to 11 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0137](https://brick.camp/entry/brick-1x2-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0137",
 "title": "Huge round wall from 1 x 2 bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Smooth circular wall or ring built from ordinary small bricks. 1 x 2 bricks are laid end to end in a circle, each turned 6 degrees from the last, inner corners meeting and a thin wedge gap outside. Courses are shifted half a brick so studs hold each brick to the two below, bending slightly to follow the curve.",
 "aliases": ["technique:0137"],
 "families": ["technique", "rings"],
 "subjects": ["large round wall", "circular enclosure", "curved brick wall", "arena or stadium ring", "round fountain basin", "big tower base", "40 stud diameter circle", "bend a brick wall into a circle"],
 "techniques": ["polygon 60", "circle"],
 "key_parts": ["3004"],
 "section": "0137.ldr",
 "model": "examples/techniques/0137-brick-bent-circle-wall/model.mpd",
 "model_sha256": "a9757275bedee6bb9d9cbb80058f69c33aa6d45c3dc4c4e19dc0603cb9d167d4",
 "parts_digest": "57d924fa011a2ead",
 "preview": "examples/techniques/0137-brick-bent-circle-wall/image.png",
 "source": "https://brick.camp/entry/brick-1x2-ring/"
}]
```
