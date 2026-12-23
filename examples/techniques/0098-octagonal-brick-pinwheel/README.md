# Square pinwheel wall of octagonal side-stud bricks

![Square pinwheel wall of octagonal side-stud bricks](image.png)

- **Need:** a square block with bricks running in four directions
- **How it works:** Four pairs of octagonal 2 x 2 bricks with side studs are each turned 90 degrees from the last, like a pinwheel. The side studs of one pair plug into the undersides of the next pair, closing a square.
- **Numbers:** 4 pairs at 90 degrees, 8 bricks; each brick 40 x 40 x 80 LDU; square 160 x 160 LDU (8 x 8 studs), 2 studs (40 LDU) deep.
- **Key parts:** 6042 2 x 2 x 3.333 octagonal brick with side studs; joins to the underside of the next pair
- **Mount:** Each pair ends in 8 top studs facing a different direction around the square, so the frame offers studs up, down, left and right. Some side studs stay free on the outer faces.
- **Adapt:** Tile several squares for a patterned wall. Keep pairs, each turned 90 degrees, so the side studs meet the undersides.
- **Care:** One pair sits 0.4 LDU off grid in the model, so only half of the stud joints are recorded.

## Place it

```json
"assets": ["../../examples/techniques/0098-octagonal-brick-pinwheel/model.mpd"]

{"id": "octagonal-brick-pinwheel", "ref": "0098 - pinwheel-square.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [50, 0, -10]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0098 - pinwheel-square.ldr` | result | square of four brick pairs running up, sideways, down and sideways | `"under": {"stud_at": [50, 0, -10]}`; 16 studs fit a host |
| `6042.dat` | segment | one octagonal brick shown alone beside the square | a part: `part 6042` lists its studs and undersides |

Source: [brick.camp 0098](https://brick.camp/entry/brick-octagonal-square/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0098",
 "title": "Square pinwheel wall of octagonal side-stud bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a square block with bricks running in four directions. Four pairs of octagonal 2 x 2 bricks with side studs are each turned 90 degrees from the last, like a pinwheel. The side studs of one pair plug into the undersides of the next pair, closing a square.",
 "aliases": ["technique:0098"],
 "families": ["technique", "directions"],
 "subjects": ["pinwheel pattern", "square frame studs four directions", "bricks turned sideways and upside down", "octagonal panel wall", "industrial greeble wall", "8x8 snot square", "rotating block layout"],
 "techniques": ["stud tilt 90", "stud tilt 180", "polygon 4"],
 "key_parts": ["6042"],
 "section": "0098 - pinwheel-square.ldr",
 "model": "examples/techniques/0098-octagonal-brick-pinwheel/model.mpd",
 "model_sha256": "69c14145462acc932cb04fbbf00180d25081dd446dcbd2ecff395bdd48f11f6a",
 "parts_digest": "62746d978394cab0",
 "preview": "examples/techniques/0098-octagonal-brick-pinwheel/image.png",
 "source": "https://brick.camp/entry/brick-octagonal-square/"
}]
```
