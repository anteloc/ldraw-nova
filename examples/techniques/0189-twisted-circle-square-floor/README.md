# Tilted round-tile floor with twisted square inlays

![Tilted round-tile floor with twisted square inlays](image.png)

- **Need:** floor pattern of circles and small squares set at odd angles
- **How it works:** Each 2 x 2 round tile locks onto four baseplate studs on a square lattice that runs diagonally across the stud grid. In every gap between four circles a 1 x 1 tile sits on one stud and is turned so its flat sides face the circles.
- **Numbers:** Grid steps of 40 and 20 LDU on the two floor axes (and the same turned 90 degrees), so pitch 44.7 and grid tilted 26.6 degrees; small tiles turned 20 degrees; about 1.6 LDU gap between square edge and circle; 20 round and 12 square tiles cover about 260 x 240.
- **Key parts:** 14769 2 x 2 round tile that sits on four studs and forms the circle grid; 3070b 1 x 1 tile turned on a single stud to fill the gap
- **Mount:** Lay directly on any studded plate or baseplate, studs up; all tiles are smooth on top.
- **Adapt:** Repeat by stepping 40 LDU along one axis and 20 along the other, and the same turned 90 degrees. Keep the 20 degree turn, or anything near it that clears the circles.
- **Care:** Some 1 x 1 tiles sit a fraction of an LDU off their stud; place them exactly on the stud when rebuilding.

## Place it

```json
"assets": ["../../examples/techniques/0189-twisted-circle-square-floor/model.mpd"]

{"id": "twisted-circle-square-floor", "ref": "0189 - circle-square-floor.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-20, 56, 20]}}
```

Its colours: 14 Yellow, 4 Red, 46 Trans_Yellow, 36 Trans_Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `4186.dat` | aid | Clear baseplate shown faintly under the pattern. | a part: `part 4186` lists its studs and undersides |
| `0189 - circle-square-floor.ldr` | result | Diagonal grid of round tiles with a twisted square in each gap. | `"on": {"socket_at": [-20, 56, 20]}`; 80 undersides fit a host; keep X -130 to 130, Z -130 to 110 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0189](https://brick.camp/entry/tile-2x2-round-tile-1x1-twisted-pattern/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0189",
 "title": "Tilted round-tile floor with twisted square inlays",
 "kind": "technique",
 "scope": "construction",
 "lesson": "floor pattern of circles and small squares set at odd angles. Each 2 x 2 round tile locks onto four baseplate studs on a square lattice that runs diagonally across the stud grid. In every gap between four circles a 1 x 1 tile sits on one stud and is turned so its flat sides face the circles.",
 "aliases": ["technique:0189"],
 "families": ["technique", "surfaces"],
 "subjects": ["floor pattern with circles and squares", "patterned pavement", "twisted tiles", "diagonal mosaic floor", "courtyard paving", "decorative plaza", "rotated square tile"],
 "techniques": [],
 "key_parts": ["14769", "3070b"],
 "section": "0189 - circle-square-floor.ldr",
 "model": "examples/techniques/0189-twisted-circle-square-floor/model.mpd",
 "model_sha256": "61c4bd69af647739bd0fc1fc22df92eb1151f4a15f3f2aaf196da58605b73fc4",
 "parts_digest": "1bc314821f5f009b",
 "preview": "examples/techniques/0189-twisted-circle-square-floor/image.png",
 "source": "https://brick.camp/entry/tile-2x2-round-tile-1x1-twisted-pattern/"
}]
```
