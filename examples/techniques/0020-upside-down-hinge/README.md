# Flip studs upside down through hinge halves

![Flip studs upside down through hinge halves](image.png)

- **Need:** I need to continue a line of bricks or plates with inverted studs
- **How it works:** Two mating hinge parts are joined by their fingers with one of them turned upside down, so studs point up on one side and down on the other. Because hinge fingers are not part of the stud-and-tube system, the mate can be inverted. Most locking pairs leave the inverted half 4 LDU higher; the 4275b/4276b and 3639/3640 pairs stay level.
- **Numbers:** Studs tilted 180 deg. Inverted half raised 4 LDU: 30365/30386/30364, 30540/30541, 30389b/40902, 44301a/44302a, 44567a/60471. Level (0 LDU): 4276b/4275b, 3640/3639. Origin spacing along the joint: 60 LDU for most pairs, 40 for 44567a/60471, 120 for 3640/3639. Listed size 5 studs x 1 stud x 1 plate, 2 parts.
- **Key parts:** 4276b old hinge plate, upright half of the flush pair; 4275b old hinge plate, inverted half of the flush pair; 3666 1x6 plates above and below that lock the flush pair into a double-studded beam; 44301a locking hinge plate, upright half; 44302a locking hinge plate, inverted half; 44567a locking hinge plate, upright half (second style); 60471 locking hinge plate, inverted half (second style); 30365 locking hinge brick, upright end of chain; 30386 locking hinge brick, inverted middle link; 30364 locking hinge brick, upright other end; 30540 locking hinge brick, upright half; 30541 locking hinge brick, inverted half; 30389b 2x2 locking hinge brick, upright half; 40902 2x2 locking hinge brick, inverted half; 3640 2x4 articulated hinge plate, upright half; 3639 2x4 articulated hinge plate, inverted half
- **Mount:** Attach the upright half by its underside or studs as normal; the other half then offers studs downward and its underside upward. The sandwich (items 15-18) is a 1x6, 3-plate beam with studs on the top and bottom faces. Up is -Y.
- **Adapt:** Choose the pair by height needed (brick or plate) and offset (0 or 4 LDU). Chain through a double-ended link (30386) to flip back upright.

## Place it

```json
"assets": ["../../examples/techniques/0020-upside-down-hinge/model.mpd"]

{"id": "upside-down-hinge", "ref": "0020 - brick-chain-flip.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-36, 25, 92]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0020 - brick-chain-flip.ldr` | result | 30365, inverted 30386, 30364: bricks go upright, inverted, upright. | `"on": {"socket_at": [-36, 25, 92]}`; 4 undersides fit a host; keep X -30 to 130, Z -10 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0020 - brick-pair-30540-30541.ldr` | variant | Locking hinge brick pair, orange half inverted. | `"on": {"socket_at": [-24, -31, 94]}`; 2 undersides fit a host; keep X -10 to 86, Z -10 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0020 - brick-2x2-pair.ldr` | variant | 2x2 hinge brick 30389b with inverted 40902. | `"on": {"socket_at": [-126, 30, -10]}`; 4 undersides fit a host; keep X -10 to 86, Z -10 to 30 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0020 - plate-pair-44301-44302.ldr` | variant | Locking hinge plates, 44302a inverted. | `"on": {"socket_at": [-126, -32, 0]}`; 2 undersides fit a host; keep X -10 to 90, Z -10 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0020 - plate-pair-44567-60471.ldr` | variant | Locking hinge plates, 60471 inverted. | `"on": {"socket_at": [-103, -72, -9]}`; 2 undersides fit a host; keep X -10 to 50, Z -10 to 30 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0020 - flush-pair-4275-4276.ldr` | variant | Old hinge plates, one inverted, level in one plate layer. | `"on": {"socket_at": [-50, 71, 31]}`; 2 undersides fit a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0020 - articulated-pair-3639-3640.ldr` | variant | 2x4 articulated hinge plates, 3639 inverted, level. | see Mount: no free stud or underside that a host can reach |
| `0020 - flush-pair-sandwich.ldr` | result | Flush pair between an upright and an inverted 1x6 plate, studs on both faces. | `"under": {"stud_at": [-10, 55, 84]}`; 6 studs fit a host |

Source: [brick.camp 0020](https://brick.camp/entry/hinge-twisted/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0020",
 "title": "Flip studs upside down through hinge halves",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I need to continue a line of bricks or plates with inverted studs. Two mating hinge parts are joined by their fingers with one of them turned upside down, so studs point up on one side and down on the other. Because hinge fingers are not part of the stud-and-tube system, the mate can be inverted. Most locking pairs leave the inverted half 4 LDU higher; the 4275b/4276b and 3639/3640 pairs stay level.",
 "aliases": ["technique:0020"],
 "families": ["technique", "directions"],
 "subjects": ["upside down studs", "inverted hinge", "stud reversal", "SNOT 180", "hinge twisted", "studs both sides", "4 LDU offset", "bottom facing studs", "studs facing down", "turn a build upside down", "studs on top and bottom"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["30364", "30365", "30386", "30389b", "30540", "30541", "3639", "3640", "3666", "40902", "4275b", "4276b", "44301a", "44302a", "44567a", "60471"],
 "section": "0020 - brick-chain-flip.ldr",
 "model": "examples/techniques/0020-upside-down-hinge/model.mpd",
 "model_sha256": "15abf0fc569f0326e268cdf0c381eb6198b16a44da655f6f03e57e2829105693",
 "parts_digest": "78221bc10baf0e19",
 "preview": "examples/techniques/0020-upside-down-hinge/image.png",
 "source": "https://brick.camp/entry/hinge-twisted/"
}]
```
