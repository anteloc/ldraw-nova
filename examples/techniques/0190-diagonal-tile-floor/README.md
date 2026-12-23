# Diagonal 2 x 2 tile floor pivoting on round plates

![Diagonal 2 x 2 tile floor pivoting on round plates](image.png)

- **Need:** floor or wall of square tiles laid at 45 degrees
- **How it works:** Each 2 x 2 tile is turned 45 degrees and sits on a single 1 x 1 round plate under its centre, which lets it rotate freely. About half of those round plates sit on baseplate studs, and rows of tiles slide past each other to make a staggered diagonal bond.
- **Numbers:** Tiles turned 45 degrees; pitch 42.4 LDU along and across the rows with a 2.4 gap; each row offset 14.1 from the next; grid repeats by (30, 30) and (20, -40) LDU on the floor axes; round plate 8 high plus tile 8.
- **Key parts:** 6141 round 1 x 1 plate that raises the tile and acts as its pivot; 3068b 2 x 2 tile turned 45 degrees on one central stud
- **Mount:** Sits on a studded plate, studs up, one plate plus tile high; the surface is smooth. Edge tiles overhang a 16 x 16 base and need trimming or a border.
- **Adapt:** Repeat with the steps (30, 30) and (20, -40) LDU on the floor axes, which keep every round plate on a whole ten. Any tile colour mix works.
- **Care:** About half of the round plates stand between four studs of the baseplate: they fit there but click onto nothing, so those tiles are held only by their neighbours. One edge tile has no round plate under it.

## Place it

```json
"assets": ["../../examples/techniques/0190-diagonal-tile-floor/model.mpd"]

{"id": "diagonal-tile-floor", "ref": "0190 - diagonal-floor.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-40, 40, -50]}}
```

Its colours: 4 Red, 14 Yellow, 47 Trans_Clear. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `3867.dat` | aid | Clear baseplate under the floor. | a part: `part 3867` lists its studs and undersides |
| `0190 - diagonal-floor.ldr` | result | Staggered rows of 45 degree tiles, each on a round plate. | `"on": {"socket_at": [-40, 40, -50]}`; 31 undersides fit a host; keep X -150 to 190, Z -150 to 190 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0190](https://brick.camp/entry/tile-2x2-twisted-on-plate/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0190",
 "title": "Diagonal 2 x 2 tile floor pivoting on round plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "floor or wall of square tiles laid at 45 degrees. Each 2 x 2 tile is turned 45 degrees and sits on a single 1 x 1 round plate under its centre, which lets it rotate freely. About half of those round plates sit on baseplate studs, and rows of tiles slide past each other to make a staggered diagonal bond.",
 "aliases": ["technique:0190"],
 "families": ["technique", "surfaces"],
 "subjects": ["tiles at 45 degrees", "diagonal floor", "diamond pattern paving", "argyle wall", "turned square tiles", "checkered floor on an angle", "harlequin flooring"],
 "techniques": [],
 "key_parts": ["3068b", "6141"],
 "section": "0190 - diagonal-floor.ldr",
 "model": "examples/techniques/0190-diagonal-tile-floor/model.mpd",
 "model_sha256": "955824e8a95786f9ad9df32bb0913c7823abf4211fa9813700127eacadd650e4",
 "parts_digest": "ddedc47a07cdbedb",
 "preview": "examples/techniques/0190-diagonal-tile-floor/image.png",
 "source": "https://brick.camp/entry/tile-2x2-twisted-on-plate/"
}]
```
