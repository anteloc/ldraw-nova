# Jagged checkerboard of slightly twisted 1x1 tiles

![Jagged checkerboard of slightly twisted 1x1 tiles](image.png)

- **Need:** A rippled or sawtooth floor texture from flat tiles
- **How it works:** Every 1x1 tile on a plate is twisted about 5 degrees the same way on its single stud. Part tolerance lets neighbours sit side by side, so their edges form a regular sawtooth.
- **Numbers:** Tiles turned about 5 degrees; 20 LDU pitch; edge steps about 1.7 LDU; 8 x 8 studs (160 x 160 LDU); 16 LDU (2 plates) tall.
- **Key parts:** 41539 8x8 base plate; 3070b 1x1 tile twisted on its stud
- **Mount:** The base plate's underside is free and the tiles face up. Use it as a floor, roof or wall surface.
- **Adapt:** Cover any area with 1x1 tiles, all turned by the same angle of about 5 degrees. One colour gives a plain rough texture.
- **Care:** Neighbouring tiles overlap very slightly in theory and rely on part tolerance. Edge tiles jut a little past the plate.

## Place it

```json
"assets": ["../../examples/techniques/0245-jagged-tile-surface/model.mpd"]

{"id": "jagged-tile-surface", "ref": "0245.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [70, 0, -90]}}
```

Its colours: 0 Black, 15 White, 71 Light_Bluish_Grey. Add `"recolour": {"0": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0245.ldr` | result | 8x8 plate covered in black and white tiles, all twisted alike. | `"on": {"socket_at": [70, 0, -90]}`; 64 undersides fit a host |

Source: [brick.camp 0245](https://brick.camp/entry/jagged-1x1-tiles/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0245",
 "title": "Jagged checkerboard of slightly twisted 1x1 tiles",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A rippled or sawtooth floor texture from flat tiles. Every 1x1 tile on a plate is twisted about 5 degrees the same way on its single stud. Part tolerance lets neighbours sit side by side, so their edges form a regular sawtooth.",
 "aliases": ["technique:0245"],
 "families": ["technique", "surfaces"],
 "subjects": ["jagged floor texture", "twisted tiles", "checkerboard floor", "chessboard", "scales or ripples surface", "rough pavement", "zigzag edge texture"],
 "techniques": [],
 "key_parts": ["3070b", "41539"],
 "section": "0245.ldr",
 "model": "examples/techniques/0245-jagged-tile-surface/model.mpd",
 "model_sha256": "bbd85d854bae811b61f9c21520cc1f365c2b41ae9d64bee09de15496f565a90e",
 "parts_digest": "5ffa62d9bd1424cf",
 "preview": "examples/techniques/0245-jagged-tile-surface/image.png",
 "source": "https://brick.camp/entry/jagged-1x1-tiles/"
}]
```
