# Sloped tiled roof from stacked 1 x 1 cones

![Sloped tiled roof from stacked 1 x 1 cones](image.png)

- **Need:** a red clay tile roof with rounded ridged tiles, sloped
- **How it works:** Stacks of 1 x 1 cones run down a 45 degree slope, alternate stacks pointing up and down the slope so their tapers nest side by side. A bar through every other stack is meant to hang it from a black ridge of stacked clip plates.
- **Numbers:** Slope 45 degrees; 10 rows of 6 cones; row pitch 16 LDU; cone pitch along the slope 24; reversed rows shifted 19 along the slope; each row about 144 long, roof about 164 wide; ridge of 20 sideways 1 x 1 plates, 160 long.
- **Key parts:** 4589 cone stacked stud into underside to make each roof rib; 30374 4L bar through alternate rows that ties them to the ridge; 6019 clip plate in the ridge that holds the bars; 4081b clip plate spacing the ridge between the bar clips
- **Mount:** The ridge strip of sideways plates is the attachment point, at the top edge of the slope; the lower ends of the cones are free.
- **Adapt:** Widen by repeating row pairs every 32 LDU with their ridge plates. Lengthen by adding cones at 24 each; mix in darker red cones for weathering.
- **Care:** Hard to build in real bricks. The reversed rows are joined to nothing but their own cones, and rows are only 16 apart though a cone is 20 wide at its rim.

## Place it

```json
"assets": ["../../examples/techniques/0196-cone-tile-roof/model.mpd"]

{"id": "cone-tile-roof", "ref": "0196.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-213.391, -32.173, 81.8], "socket_axis": [-0.707107, 0.707107, 0.0]}}
```

Its colours: 4 Red, 0 Black, 320 Dark_Red. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0196.ldr` | result | One sloped roof panel of alternating cone rows hanging from a ridge strip. | `"on": {"socket_at": [-213.391, -32.173, 81.8], "socket_axis": [-0.707107, 0.707107, 0.0]}`; 1 underside fits a host; keep X -10 to 10, Z -10 to 138 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0196](https://brick.camp/entry/cone-1x1-roof/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0196",
 "title": "Sloped tiled roof from stacked 1 x 1 cones",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a red clay tile roof with rounded ridged tiles, sloped. Stacks of 1 x 1 cones run down a 45 degree slope, alternate stacks pointing up and down the slope so their tapers nest side by side. A bar through every other stack is meant to hang it from a black ridge of stacked clip plates.",
 "aliases": ["technique:0196"],
 "families": ["technique", "surfaces"],
 "subjects": ["clay tile roof", "spanish roof tiles", "terracotta roof", "ridged sloped roof", "45 degree roof", "round shingles", "cottage or temple roof"],
 "techniques": [],
 "key_parts": ["30374", "4081b", "4589", "6019"],
 "section": "0196.ldr",
 "model": "examples/techniques/0196-cone-tile-roof/model.mpd",
 "model_sha256": "8825c29a2e7998cd7387f73315cfd508704a4e831c3eb8bfa493196d5821cf00",
 "parts_digest": "576ab1c5461d1dde",
 "preview": "examples/techniques/0196-cone-tile-roof/image.png",
 "source": "https://brick.camp/entry/cone-1x1-roof/"
}]
```
