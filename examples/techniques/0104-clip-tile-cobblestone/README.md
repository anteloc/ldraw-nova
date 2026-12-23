# Gravel road from loose clip tiles standing on edge

![Gravel road from loose clip tiles standing on edge](image.png)

- **Need:** A rough cobblestone or gravel paving texture for a road
- **How it works:** 1x1 tiles with clips stand on edge in clusters of four, each turned about 90 degrees from the next like a pinwheel. They are laid loose with no joints, and the clusters pack side by side so the edges and clips read as small irregular stones.
- **Numbers:** 4 tiles per cluster; cluster pitch 35.7 LDU along X and 36 LDU along Z; tiles turned about 6 to 7 degrees off the grid; field of 7 rows of 30 tiles.
- **Key parts:** 2555 tile with clip, stood on edge to make one stone of the pattern
- **Mount:** Nothing clicks: the tiles rest loose on a flat surface, best inside a recessed bed with walls or tiles around it. Up is -Y.
- **Adapt:** Add or remove clusters at 35.7 by 36 LDU pitch to fit any area; mix light and dark grey at random.
- **Care:** No joint holds any tile; the field needs a border to stay in place.

## Place it

```json
"assets": ["../../examples/techniques/0104-clip-tile-cobblestone/model.mpd"]

{"id": "clip-tile-cobblestone", "ref": "0104 - clip-tile-cobblestone.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [14.544, -20.888, 204.474], "socket_axis": [-0.104528, 0.0, 0.994522]}}
```

Its colours: 71 Light_Bluish_Grey, 72 Dark_Bluish_Grey. Add `"recolour": {"71": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0104 - clip-tile-loose-row.ldr` | exploded view | Front row of clusters, spread apart then closing up, showing how they pack | – |
| `0104 - clip-tile-cobblestone.ldr` | result | Paved field of grey clip tiles standing on edge in pinwheel clusters | `"on": {"socket_at": [14.544, -20.888, 204.474], "socket_axis": [-0.104528, 0.0, 0.994522]}`; 1 underside fits a host |

Source: [brick.camp 0104](https://brick.camp/entry/clip-gravel-road/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0104",
 "title": "Gravel road from loose clip tiles standing on edge",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A rough cobblestone or gravel paving texture for a road. 1x1 tiles with clips stand on edge in clusters of four, each turned about 90 degrees from the next like a pinwheel. They are laid loose with no joints, and the clusters pack side by side so the edges and clips read as small irregular stones.",
 "aliases": ["technique:0104"],
 "families": ["technique", "surfaces"],
 "subjects": ["cobblestone street", "gravel road texture", "rough stone paving", "rocky path for a castle", "loose tile floor pattern", "medieval town road", "pebbled ground", "textured courtyard"],
 "techniques": [],
 "key_parts": ["2555"],
 "section": "0104 - clip-tile-cobblestone.ldr",
 "model": "examples/techniques/0104-clip-tile-cobblestone/model.mpd",
 "model_sha256": "1325aec35bc7d765946ab65ce753ec085a8fc18a2007619038d0f8c81a0fc2b2",
 "parts_digest": "bdfc24107fc1d9a0",
 "preview": "examples/techniques/0104-clip-tile-cobblestone/image.png",
 "source": "https://brick.camp/entry/clip-gravel-road/"
}]
```
