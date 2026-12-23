# Cobblestone road of 1 x 1 tiles in shifted rows

![Cobblestone road of 1 x 1 tiles in shifted rows](image.png)

- **Need:** cobbled street or paving with staggered stones
- **How it works:** Rows of 1 x 1 tiles on 1 x 6 plates rest on a support column of jumper plates and 1 x 2 plates, which shifts each row half a stud from the last. Each row end has a sideways headlight brick holding the row through a 1 x 1 plate and carrying an upright slope as a kerb face.
- **Numbers:** Row pitch 20 LDU, shift 10 LDU per row (edge about 26.6 degrees off square); 10 rows; rows of 6 or 12 tiles; 40 LDU (5 plates) from tile tops to the bottom of the end slopes.
- **Key parts:** 3070b the 1 x 1 tile that reads as one cobble; 3666 1 x 6 plate carrying one row section; 3794b jumper plate giving the half stud shift; 3023b 1 x 2 plate alternating with the jumper; 4070 headlight brick on its side at the row end; 3024 1 x 1 plate joining the headlight brick to the row; 85984 1 x 2 slope closing the road edge
- **Mount:** The support plates underneath have free undersides to fix to a frame or base; the tile face is up and the slope kerb faces sideways.
- **Adapt:** Add rows on the same 20 and 10 LDU steps, lengthen rows with more 1 x 6 plates, and mix stone colours.
- **Care:** The second, further set of 1 x 6 plates has no support under most of its rows in this model; add support plates there. The half stud shift makes the sides run diagonally.

## Place it

```json
"assets": ["../../examples/techniques/0130-tile-cobblestone-road/model.mpd"]

{"id": "tile-cobblestone-road", "ref": "0130 - cobblestone-road.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-30, -32, 80]}}
```

Its colours: 71 Light_Bluish_Grey, 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"71": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0130 - cobblestone-road.ldr` | result | Grey tiled road with staggered rows, one row and support parts coloured. | `"on": {"socket_at": [-30, -32, 80]}`; 34 undersides fit a host; other parts reach 16 LDU past it, so join through 3 stacked 1 x 1 round plates (85861) |
| `0130 - row-exploded.ldr` | exploded view | One row section pulled apart: tiles, 1 x 6 plate, 1 x 1 plate, headlight brick, slope. | – |

Source: [brick.camp 0130](https://brick.camp/entry/tile-1x1-cobblestone/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0130",
 "title": "Cobblestone road of 1 x 1 tiles in shifted rows",
 "kind": "technique",
 "scope": "construction",
 "lesson": "cobbled street or paving with staggered stones. Rows of 1 x 1 tiles on 1 x 6 plates rest on a support column of jumper plates and 1 x 2 plates, which shifts each row half a stud from the last. Each row end has a sideways headlight brick holding the row through a 1 x 1 plate and carrying an upright slope as a kerb face.",
 "aliases": ["technique:0130"],
 "families": ["technique", "surfaces"],
 "subjects": ["cobblestone street", "paved road", "old town pavement", "level crossing road surface", "staggered stone floor", "courtyard paving", "small square stones pattern", "castle floor"],
 "techniques": [],
 "key_parts": ["3023b", "3024", "3070b", "3666", "3794b", "4070", "85984"],
 "section": "0130 - cobblestone-road.ldr",
 "model": "examples/techniques/0130-tile-cobblestone-road/model.mpd",
 "model_sha256": "4ce4e5fd31cd5502a5afc259f81ba3d9e94d69ed5bcf22672721286c77504d88",
 "parts_digest": "cfc86de310e762c2",
 "preview": "examples/techniques/0130-tile-cobblestone-road/image.png",
 "source": "https://brick.camp/entry/tile-1x1-cobblestone/"
}]
```
