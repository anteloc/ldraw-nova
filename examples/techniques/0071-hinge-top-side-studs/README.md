# Hinge brick top swung to face studs sideways

![Hinge brick top swung to face studs sideways](image.png)

- **Need:** two studs facing forward within one brick height
- **How it works:** The hinge top is clipped into the hinge base and swung down 90 degrees. Its plate then stands upright on the front of the base, studs facing sideways.
- **Numbers:** Studs turned 90 degrees; 1 x 2 footprint, 1 brick (24 LDU) tall; upright face 20 LDU tall above a 4 LDU base lip, flush with the base front; stud centres 10 LDU below the base top.
- **Key parts:** 3937 1 x 2 hinge base, mounts on studs; 3938 1 x 2 hinge top, swung to carry the sideways studs
- **Mount:** The base underside mounts on two studs; the two tilted studs face out sideways.
- **Adapt:** Set the top at other angles for slopes, or repeat bases side by side every 40 LDU for a longer sideways strip.
- **Care:** The hinge swivels, so the angle is held only by friction or by surrounding parts.

## Place it

```json
"assets": ["../../examples/techniques/0071-hinge-top-side-studs/model.mpd"]

{"id": "hinge-top-side-studs", "ref": "0071 - hinge-top-side-studs.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 24, 0]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0071 - hinge-top-side-studs.ldr` | result | Hinge base with its top tilted 90 degrees, studs facing front. | `"on": {"socket_at": [-10, 24, 0]}`; 2 undersides fit a host |
| `0071 - hinge-top-side-studs-exploded.ldr` | exploded view | Top lifted out of the base. | – |
| `0071 - hinge-top-side-studs-front.ldr` | other view | The tilted hinge turned to show its front face. | – |
| `3004.dat` | aid | 1 x 2 brick beside it to compare height. | a part: `part 3004` lists its studs and undersides |

Source: [brick.camp 0071](https://brick.camp/entry/hinge-topbase-tilted/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0071",
 "title": "Hinge brick top swung to face studs sideways",
 "kind": "technique",
 "scope": "construction",
 "lesson": "two studs facing forward within one brick height. The hinge top is clipped into the hinge base and swung down 90 degrees. Its plate then stands upright on the front of the base, studs facing sideways.",
 "aliases": ["technique:0071"],
 "families": ["technique", "directions"],
 "subjects": ["side facing studs", "sideways building without SNOT bricks", "hinge at 90 degrees", "vertical tile facade", "headlights facing forward", "adjustable angle studs", "one brick high side mount", "swinging panel"],
 "techniques": ["stud tilt 90"],
 "key_parts": ["3937", "3938"],
 "section": "0071 - hinge-top-side-studs.ldr",
 "model": "examples/techniques/0071-hinge-top-side-studs/model.mpd",
 "model_sha256": "3b88a0e032b069a0d565cd681c05cff75a1803d058779582a2a7c4326b7b6e8f",
 "parts_digest": "436a5443f8ecf664",
 "preview": "examples/techniques/0071-hinge-top-side-studs/image.png",
 "source": "https://brick.camp/entry/hinge-topbase-tilted/"
}]
```
