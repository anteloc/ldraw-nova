# Sliding round plate between door rails

![Sliding round plate between door rails](image.png)

- **Need:** I want a studded carriage that slides along a straight track
- **How it works:** Two lines of 1x2 door-rail plates face each other with a 2-stud gap, rail lips pointing inward. A 2x2 round plate sits in the gap, held on the rails, and can slide along them. 1x2 plates under the rails fix them to a 4x4 base and raise them so the disc clears the base.
- **Numbers:** Gap between rail plate bodies 40 LDU. Rail pair centres 60 LDU apart. Disc top stands 5 LDU above the rail plate tops and its bottom 3 LDU below them. Base top to disc bottom 13 LDU. Slide runs along X, continuous (off-grid). Footprint 4 x 4 studs; listed height 4 plates. 10 parts.
- **Key parts:** 32028 1x2 plate with door rail, forms the track; 3023b 1x2 plate spacer under each rail; 4032a 2x2 round plate, the sliding carriage; 3031 4x4 base plate
- **Mount:** Base underside goes onto studs. The 8 rail plate studs and the 4 disc studs are free on top; up is -Y. The disc moves along X.
- **Adapt:** Lengthen the track with more 32028 and 3023b pairs and a longer base. Put stops at the ends if the disc must not leave the track.

## Place it

```json
"assets": ["../../examples/techniques/0195-sliding-round-plate/model.mpd"]

{"id": "sliding-round-plate", "ref": "0195.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-90, 48, -30]}}
```

Its colours: 7 Light_Grey, 8 Dark_Grey, 14 Yellow, 15 White. Add `"recolour": {"7": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0195.ldr` | result | 4x4 base, two raised 4-stud rails and a sliding yellow 2x2 round plate. | `"on": {"socket_at": [-90, 48, -30]}`; 16 undersides fit a host |

Source: [brick.camp 0195](https://brick.camp/entry/plate-2x2-round-on-door-rails/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0195",
 "title": "Sliding round plate between door rails",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I want a studded carriage that slides along a straight track. Two lines of 1x2 door-rail plates face each other with a 2-stud gap, rail lips pointing inward. A 2x2 round plate sits in the gap, held on the rails, and can slide along them. 1x2 plates under the rails fix them to a 4x4 base and raise them so the disc clears the base.",
 "aliases": ["technique:0195"],
 "families": ["technique", "mechanisms"],
 "subjects": ["sliding mechanism", "door rail", "slider", "linear track", "moving carriage", "sliding plate", "round plate slide", "sliding part", "slider in a track", "moving hatch"],
 "techniques": ["stud lift 3", "stud lift 5", "stud shift"],
 "key_parts": ["3023b", "3031", "32028", "4032a"],
 "section": "0195.ldr",
 "model": "examples/techniques/0195-sliding-round-plate/model.mpd",
 "model_sha256": "a8f62da19eba88010621b898c4a9f4bc60c4e1b6959ea15f4b6493e1b5648169",
 "parts_digest": "b03ce864535dca4f",
 "preview": "examples/techniques/0195-sliding-round-plate/image.png",
 "source": "https://brick.camp/entry/plate-2x2-round-on-door-rails/"
}]
```
