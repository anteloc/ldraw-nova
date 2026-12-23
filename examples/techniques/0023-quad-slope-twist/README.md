# Join two quad inverted slopes face to face at 45 degrees

![Join two quad inverted slopes face to face at 45 degrees](image.png)

- **Need:** faceted two-way slope body with halves turned 45 degrees
- **How it works:** Two 6x6 quadruple inverted slopes are placed wide face to wide face, one upside down and turned 45 degrees about the vertical. The author reports that this unusual connection is stable; the model data does not identify which studs lock.
- **Numbers:** One half turned 180 degrees over and 45 degrees about the vertical. Each half 6 x 6 studs (120 LDU); across the diagonal about 170 LDU. Total height 96 LDU (4 bricks). Both origins at the same point.
- **Key parts:** 30373 6x6x2 quadruple inverted slope, used twice with wide faces together
- **Mount:** The narrow ends face up and down and show the hollow underside tubes of each slope; studs can enter them from above or below.
- **Adapt:** Keep the two origins on one axis and the 45 degree turn; build on each narrow end as needed.
- **Care:** No joint is found by the model data; the hold relies on the author's claim.

## Place it

```json
"assets": ["../../examples/techniques/0023-quad-slope-twist/model.mpd"]

{"id": "quad-slope-twist", "ref": "0023.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 48, -10]}}
```

Its colours: 25 Orange. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0023.ldr` | result | Two quad inverted slopes forming a double-ended body with an eight-pointed outline. | `"on": {"socket_at": [-10, 48, -10]}`; 16 undersides fit a host; keep X -50 to 70, Z -50 to 70 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0023](https://brick.camp/entry/slope-inv-6x6x2-quad-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0023",
 "title": "Join two quad inverted slopes face to face at 45 degrees",
 "kind": "technique",
 "scope": "construction",
 "lesson": "faceted two-way slope body with halves turned 45 degrees. Two 6x6 quadruple inverted slopes are placed wide face to wide face, one upside down and turned 45 degrees about the vertical. The author reports that this unusual connection is stable; the model data does not identify which studs lock.",
 "aliases": ["technique:0023"],
 "families": ["technique", "directions"],
 "subjects": ["eight pointed star body", "rotate slope 45 degrees", "spaceship core both directions", "faceted turret or lantern", "double sided hull shape", "upside down slopes joined", "octagonal star tower middle", "odd stud connection turned 45"],
 "techniques": ["stud tilt 180", "stud turn 45"],
 "key_parts": ["30373"],
 "section": "0023.ldr",
 "model": "examples/techniques/0023-quad-slope-twist/model.mpd",
 "model_sha256": "0f6c50baa871a4925683834f9c3674bb7cb8b5717a728a72a0a017fcda57d20d",
 "parts_digest": "81acdd7982c9d450",
 "preview": "examples/techniques/0023-quad-slope-twist/image.png",
 "source": "https://brick.camp/entry/slope-inv-6x6x2-quad-snot/"
}]
```
