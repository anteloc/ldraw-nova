# Round ring of cheese slopes clipped to quarter fences

![Round ring of cheese slopes clipped to quarter fences](image.png)

- **Need:** A smooth round striped ring, drum or collar from small slopes
- **How it works:** Four quarter-round spindled fences make a circle, locked by rounded-end tiles that bridge the fence studs. Small stacks of a clip plate, a plate and a 31 degree slope stand upright and clip onto the spindles, each turned to follow the circle, with the slopes filling the wedge gaps.
- **Numbers:** 20 segments at 18 degree pitch (20-sided ring); segment centres about 84 LDU from the axis; about 200 LDU (10 studs) across; fences 48 LDU (2 bricks) tall plus an 8 LDU tile; each segment 40 LDU tall.
- **Key parts:** 30056 quarter-round spindled fence; four form the inner circle and give the bars; 60470a clip plate that grips a spindle; 85984 1x2 31 degree slope that fills the wedge between neighbours; 3023b plate that sets the segment thickness; 1126 rounded-end tile bridging two quarter fences
- **Mount:** The ring stands with its axis vertical on the fence undersides. The tiles cover the fence studs, so swap a tile for a plate to attach something above.
- **Adapt:** For a taller drum replace the 1x2 plates with longer plates and add more slopes along each segment; the fence circle and the 20 segments stay the same.
- **Care:** The four fence quarters are tied only by the tiles; the segments are held by clip friction.

## Place it

```json
"assets": ["../../examples/techniques/0242-cheese-slope-ring/model.mpd"]

{"id": "cheese-slope-ring", "ref": "0242.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [30, 0, -50]}}
```

Its colours: 10 Bright_Green, 14 Yellow, 0 Black. Add `"recolour": {"10": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0242.ldr` | result | Closed 20-sided ring of striped slope segments around a fence circle. | `"on": {"socket_at": [30, 0, -50]}`; 24 undersides fit a host; keep X -110 to 50, Z -30 to 130 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0242 - clipped-cheese.ldr` | segment | One repeated unit: clip plate, plain plate and 1x2 slope. | `"on": {"socket_at": [-10, 0, 7]}`; 2 undersides fit a host |

Source: [brick.camp 0242](https://brick.camp/entry/cheese-clipped-to-quarter-round-fences/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0242",
 "title": "Round ring of cheese slopes clipped to quarter fences",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A smooth round striped ring, drum or collar from small slopes. Four quarter-round spindled fences make a circle, locked by rounded-end tiles that bridge the fence studs. Small stacks of a clip plate, a plate and a 31 degree slope stand upright and clip onto the spindles, each turned to follow the circle, with the slopes filling the wedge gaps.",
 "aliases": ["technique:0242"],
 "families": ["technique", "rings"],
 "subjects": ["round ring from slopes", "circular drum with stripes", "smooth circle for a turbine or wheel", "round tower collar", "20-sided circle", "jet engine casing ring", "clip slopes around a fence", "cylinder made of small wedges"],
 "techniques": ["circle", "polygon 20"],
 "key_parts": ["1126", "30056", "3023b", "60470a", "85984"],
 "section": "0242.ldr",
 "model": "examples/techniques/0242-cheese-slope-ring/model.mpd",
 "model_sha256": "c390441a247a8ebc345d300055aaafa585ad4cc68d498c3a8b9eecbb1bcd66e4",
 "parts_digest": "0a078560ac7a34a2",
 "preview": "examples/techniques/0242-cheese-slope-ring/image.png",
 "source": "https://brick.camp/entry/cheese-clipped-to-quarter-round-fences/"
}]
```
