# Grille tiles and levers make a tiny inverted build point

![Grille tiles and levers make a tiny inverted build point](image.png)

- **Need:** a very thin way to turn studs upside down
- **How it works:** Two grille tiles are placed face to face, with two control levers lying in their grooves. The levers key the tiles together by friction, so both hollow undersides face outward, one up and one down.
- **Numbers:** Stud direction reversed 180 degrees; tiles 40 x 20 LDU; 16 LDU (2 plates) thick; levers 8 LDU apart, ball ends protruding; about 3 studs long overall.
- **Key parts:** 2412b grille tiles whose grooves hold the lever shafts; 4593 lever shafts act as pins between the two tiles
- **Mount:** The lower tile's underside sits on studs pointing up; the upper tile's underside faces up and takes parts built upside down. Lever balls stick out at one end.
- **Adapt:** Use for small details only. For a longer join repeat the pair; the grooves must face each other.
- **Care:** Held only by friction, best used for details.

## Place it

```json
"assets": ["../../examples/techniques/0070-grille-lever-inverter/model.mpd"]

{"id": "grille-lever-inverter", "ref": "0070 - grille-lever-inverter.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 8, 0]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0070 - grille-lever-inverter.ldr` | result | Two face to face grille tiles with two levers in the grooves. | `"on": {"socket_at": [-10, 8, 0]}`; 2 undersides fit a host |
| `0070 - grille-lever-inverter-exploded.ldr` | exploded view | Upper tile and one lever lifted to show the grooves. | – |

Source: [brick.camp 0070](https://brick.camp/entry/grilled-lever-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0070",
 "title": "Grille tiles and levers make a tiny inverted build point",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a very thin way to turn studs upside down. Two grille tiles are placed face to face, with two control levers lying in their grooves. The levers key the tiles together by friction, so both hollow undersides face outward, one up and one down.",
 "aliases": ["technique:0070"],
 "families": ["technique", "directions"],
 "subjects": ["upside down building in small space", "180 degree stud reversal", "two plates thick SNOT", "levers in grille slots", "exhaust pipes", "twin gun barrels", "engine detail", "tiles back to back"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["2412b", "4593"],
 "section": "0070 - grille-lever-inverter.ldr",
 "model": "examples/techniques/0070-grille-lever-inverter/model.mpd",
 "model_sha256": "6b6fc5f574f553b7268f886aa226407e1f0eb1f43f519c5cf60fb8f044ef07fa",
 "parts_digest": "0b0c9c47526c53bc",
 "preview": "examples/techniques/0070-grille-lever-inverter/image.png",
 "source": "https://brick.camp/entry/grilled-lever-snot/"
}]
```
