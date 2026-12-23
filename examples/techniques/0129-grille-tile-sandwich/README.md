# Grille tiles interlocked for a 4 LDU offset

![Grille tiles interlocked for a 4 LDU offset](image.png)

- **Need:** shift parts 4 LDU sideways, one and a half plates thick
- **How it works:** Two 1 x 2 grille tiles are pressed groove to groove, one upside down, with the ridges of one in the grooves of the other. This sets one 4 LDU to the side of the other, and both outer faces are tile undersides.
- **Numbers:** Sideways shift 4 LDU across the grooves; ridges overlap 4 LDU; pair 12 LDU thick (1.5 plates); two pairs equal one brick (24 LDU); each tile 40 x 20 LDU.
- **Key parts:** 2412b 1 x 2 grille tile; two mesh by their grooves
- **Mount:** Both outer faces are undersides, one facing down and one up, so each can take the studs of a neighbouring part.
- **Adapt:** Stack two pairs to make one brick of height. The shift comes from the groove spacing, so keep the grilles parallel.
- **Care:** Loose fit: the grooves do not clutch, so something must hold the two faces.

## Place it

```json
"assets": ["../../examples/techniques/0129-grille-tile-sandwich/model.mpd"]

{"id": "grille-tile-sandwich", "ref": "0129 - grille-sandwich.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-8, -5, -10]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0129 - grille-sandwich.ldr` | result | Two meshed grilles offset sideways by 4 LDU. | `"on": {"socket_at": [-8, -5, -10]}`; 2 undersides fit a host |
| `0129 - grille-sandwich-exploded.ldr` | exploded view | The two grilles separated to show the facing grooves. | – |

Source: [brick.camp 0129](https://brick.camp/entry/tile-grille-sandwich-offset/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0129",
 "title": "Grille tiles interlocked for a 4 LDU offset",
 "kind": "technique",
 "scope": "construction",
 "lesson": "shift parts 4 LDU sideways, one and a half plates thick. Two 1 x 2 grille tiles are pressed groove to groove, one upside down, with the ridges of one in the grooves of the other. This sets one 4 LDU to the side of the other, and both outer faces are tile undersides.",
 "aliases": ["technique:0129"],
 "families": ["technique", "offsets"],
 "subjects": ["half plate offset", "tiny sideways shift", "4 LDU offset", "one and a half plate thickness", "grille tiles stacked together", "fill a brick height with tiles", "micro alignment trick", "double sided underside spacer"],
 "techniques": ["stud tilt 180", "stud shift 4"],
 "key_parts": ["2412b"],
 "section": "0129 - grille-sandwich.ldr",
 "model": "examples/techniques/0129-grille-tile-sandwich/model.mpd",
 "model_sha256": "60138bd662918494c4a1976ef29664d124ed55128d7e59fac4ffb779f3d9ffdb",
 "parts_digest": "4644ed2ce7107542",
 "preview": "examples/techniques/0129-grille-tile-sandwich/image.png",
 "source": "https://brick.camp/entry/tile-grille-sandwich-offset/"
}]
```
