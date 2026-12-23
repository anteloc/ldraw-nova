# Tiles stand upright in round plate undersides

![Tiles stand upright in round plate undersides](image.png)

- **Need:** a tiny square post with smooth faces between two round plates
- **How it works:** Four tiles stand on edge in a pinwheel, each pushed 4 LDU into the underside of a 2 x 2 round plate. A second plate, turned upside down below, takes their other ends, giving a smooth square shaft with studs facing both up and down.
- **Numbers:** Square 32 x 32 LDU outside; tiles 8 LDU thick, each offset 2 LDU from centre; 1 x 2 tiles leave 32 LDU between the plates and 48 LDU from plate face to plate face.
- **Key parts:** 4032b round 2 x 2 plate whose underside takes the tile edges; 3069b 1 x 2 tiles standing upright as the faces of the tall post; 3070b 1 x 1 tiles as the short version
- **Mount:** Tall post: studs free on top of the upper plate and under the lower one. Short version: studs point down and the tile tops are free.
- **Adapt:** Use 1 x 1 or 1 x 2 tiles for the height wanted; keep the pinwheel so each tile ends against the next. Tile colours can alternate.
- **Care:** Tiles are held only by friction at their ends, with no stud joint.

## Place it

```json
"assets": ["../../examples/techniques/0254-tiles-in-plate-underside/model.mpd"]

{"id": "tiles-in-plate-underside", "ref": "0254 - tile-post.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-10, -48, -10]}}
```

Its colours: 0 Black, 72 Dark_Bluish_Grey, 71 Light_Bluish_Grey. Add `"recolour": {"0": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0254 - tile-post.ldr` | result | Four upright 1 x 2 tiles held between two round plates, one upside down. | `"under": {"stud_at": [-10, -48, -10]}`; 4 studs fit a host |
| `0254 - short-tile-cup.ldr` | variant | Four upright 1 x 1 tiles held in one upside-down round plate, open at the top. | `"under": {"stud_at": [45, 0, 25], "stud_axis": "+Y"}`; 4 studs fit a host |

Source: [brick.camp 0254](https://brick.camp/entry/tiles-in-2x2-plate-underside/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0254",
 "title": "Tiles stand upright in round plate undersides",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a tiny square post with smooth faces between two round plates. Four tiles stand on edge in a pinwheel, each pushed 4 LDU into the underside of a 2 x 2 round plate. A second plate, turned upside down below, takes their other ends, giving a smooth square shaft with studs facing both up and down.",
 "aliases": ["technique:0254"],
 "families": ["technique", "directions"],
 "subjects": ["small square pillar", "smooth sided post between round plates", "lantern", "tiny window frame", "studs facing up and down", "chimney detail", "pedestal", "hide tiles inside a plate"],
 "techniques": ["stud tilt 180", "polygon 4"],
 "key_parts": ["3069b", "3070b", "4032b"],
 "section": "0254 - tile-post.ldr",
 "model": "examples/techniques/0254-tiles-in-plate-underside/model.mpd",
 "model_sha256": "03df85df993824f7e55b0a9b2b5e212e143c2d92ef434db29647f6d3f9dd6a59",
 "parts_digest": "c396063e245e8f69",
 "preview": "examples/techniques/0254-tiles-in-plate-underside/image.png",
 "source": "https://brick.camp/entry/tiles-in-2x2-plate-underside/"
}]
```
