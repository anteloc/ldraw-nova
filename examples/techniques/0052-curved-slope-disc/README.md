# Hexagon plate ringed by curved slopes

![Hexagon plate ringed by curved slopes](image.png)

- **Need:** small round disc or ring from curved slopes
- **How it works:** Six 1 x 1 headlight bricks lie around a 6 x 6 hexagonal plate, each with a stud facing outward that holds a 3 x 1 curved slope. The slopes stand on edge and follow one another into a circle, with every brick turned 5 degrees off the hexagon's axes.
- **Numbers:** 6 segments, 60 degrees apart, bricks turned 5 degrees from the axes. Slope origins about 68 LDU from the centre. About 6 x 6 studs, 4 plates high.
- **Key parts:** 64566 6 x 6 hexagonal plate carrying the ring; 4070 headlight bricks lying down, stud outward; 50950 curved slopes standing on edge, forming the circle; 6541 Technic brick used in place of the headlight brick in the variant
- **Mount:** The hexagonal plate's underside and rim clips are free; the ring lies flat with the plate at the bottom.
- **Adapt:** Either 1 x 1 brick works. Keep six equal segments at 60 degrees and the 5 degree turn so the slopes meet.
- **Care:** No joint was found between the plate and the bricks. The source says the bricks are canted 5 degrees in.

## Place it

```json
"assets": ["../../examples/techniques/0052-curved-slope-disc/model.mpd"]

{"id": "curved-slope-disc", "ref": "0052 - curved-slope-disc.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, 8, 20]}}
```

Its colours: 14 Yellow, 25 Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0052 - curved-slope-disc.ldr` | result | Hexagonal plate with six headlight bricks and six curved slopes. | `"on": {"socket_at": [0, 8, 20]}`; 4 undersides fit a host; keep X -60 to 60, Z -44 to 84 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0052 - curved-slope-disc-technic-brick.ldr` | variant | Same ring using 1 x 1 Technic bricks with hole. | `"on": {"socket_at": [160, 8, 20]}`; 4 undersides fit a host; keep X -60 to 60, Z -44 to 84 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `64566.dat` | aid | Bare hexagonal plate shown for reference. | a part: `part 64566` lists its studs and undersides |

Source: [brick.camp 0052](https://brick.camp/entry/hexagonal-plate-with-curved-slopes-3x1/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0052",
 "title": "Hexagon plate ringed by curved slopes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "small round disc or ring from curved slopes. Six 1 x 1 headlight bricks lie around a 6 x 6 hexagonal plate, each with a stud facing outward that holds a 3 x 1 curved slope. The slopes stand on edge and follow one another into a circle, with every brick turned 5 degrees off the hexagon's axes.",
 "aliases": ["technique:0052"],
 "families": ["technique", "rings"],
 "subjects": ["small round disc", "circle from curved slopes", "wheel or turbine shape", "round tank base", "hexagon to circle", "swirl ring", "round table or platform", "engine intake ring", "flying saucer"],
 "techniques": ["polygon 6", "circle"],
 "key_parts": ["4070", "50950", "64566", "6541"],
 "section": "0052 - curved-slope-disc.ldr",
 "model": "examples/techniques/0052-curved-slope-disc/model.mpd",
 "model_sha256": "f71bb65e3053da2803556485b6f5149bc9b4bea09e93b5205053ac85907a7fe4",
 "parts_digest": "4c6c153b6212d126",
 "preview": "examples/techniques/0052-curved-slope-disc/image.png",
 "source": "https://brick.camp/entry/hexagonal-plate-with-curved-slopes-3x1/"
}]
```
