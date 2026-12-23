# Diamond tile lattice wedged between turned bricks

![Diamond tile lattice wedged between turned bricks](image.png)

- **Need:** a studless 45 degree lattice or diamond window pattern
- **How it works:** 1 x 1 bricks stand one per baseplate stud, each turned 45 degrees, so diagonal neighbours leave a gap about one plate wide. Tiles stood on edge fill the gaps: long 1 x 6 tiles one way and 1 x 1 tiles the other.
- **Numbers:** Bricks turned 45 degrees at 28.28 LDU pitch (one stud diagonally), gap 8.28 against tile thickness 8. 4 x 4 bricks, 5 tiles 1 x 6, 20 tiles 1 x 1; square of about 121 x 121 LDU.
- **Key parts:** 3005 turned 1 x 1 brick seated on one stud; 6636 long tile on edge forming continuous lattice bars; 3070b short tile on edge closing the cross gaps; 3811 baseplate that locates the bricks
- **Mount:** Bricks stud onto a baseplate or plate from above; tile faces and edges stay smooth. Up is -Y.
- **Adapt:** Enlarge the diamond by adding bricks on diagonal studs and lengthening the tile bars; keep the 28.28 pitch and 45 degree turn.
- **Care:** Standing tiles are held only by wedging. The model draws them at y -88, above the brick bodies, so set their real height yourself.

## Place it

```json
"assets": ["../../examples/techniques/0115-diagonal-tile-lattice/model.mpd"]

{"id": "diagonal-tile-lattice", "ref": "0115 - diagonal-tile-lattice.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [195, -48, -130]}}
```

Its colours: 4 Red, 14 Yellow. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `3811.dat` | aid | Baseplate that holds the turned bricks. | a part: `part 3811` lists its studs and undersides |
| `3005.dat` | aid | One brick turned 45 degrees on a single stud, to show the principle. | a part: `part 3005` lists its studs and undersides |
| `0115 - diagonal-tile-lattice.ldr` | result | 4 x 4 turned bricks with standing tiles wedged between them. | `"on": {"socket_at": [195, -48, -130]}`; 1 underside fits a host |
| `0115 - tile-stack-side-view.ldr` | aid | Side view comparing a stack of plates and a tile with a tile on edge. | – |

Source: [brick.camp 0115](https://brick.camp/entry/tile-snir-square/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0115",
 "title": "Diamond tile lattice wedged between turned bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a studless 45 degree lattice or diamond window pattern. 1 x 1 bricks stand one per baseplate stud, each turned 45 degrees, so diagonal neighbours leave a gap about one plate wide. Tiles stood on edge fill the gaps: long 1 x 6 tiles one way and 1 x 1 tiles the other.",
 "aliases": ["technique:0115"],
 "families": ["technique", "surfaces"],
 "subjects": ["diamond lattice", "diagonal grid pattern", "45 degree tile mosaic", "leaded window", "studless decorative panel", "trellis", "argyle floor", "criss cross grille"],
 "techniques": [],
 "key_parts": ["3005", "3070b", "3811", "6636"],
 "section": "0115 - diagonal-tile-lattice.ldr",
 "model": "examples/techniques/0115-diagonal-tile-lattice/model.mpd",
 "model_sha256": "31f7ede99acaa37caafe64af5ecb9efc576656e261bd6e0a258d609103713abc",
 "parts_digest": "5beb230192f36206",
 "preview": "examples/techniques/0115-diagonal-tile-lattice/image.png",
 "source": "https://brick.camp/entry/tile-snir-square/"
}]
```
