# Interlocking clip rows forming a wavy line

![Interlocking clip rows forming a wavy line](image.png)

- **Need:** a wavy or scalloped decorative line
- **How it works:** Two facing rows of clip parts are offset by half a stud so their open clips nest into a continuous wave. A sideways stack of plates between two brackets sets the distance between the rows.
- **Numbers:** Clip pitch 20 LDU per row, rows offset 10 LDU. Row carriers 48 LDU apart (bracket, 5 plates, bracket). Main wave: one 1 x 4 tile (80 LDU) plus two more clips per row.
- **Key parts:** 60897 plate with clip, upright version of the wave; 4070 headlight brick holding a sideways clip tile; 15712 clip tile on edge forming the wave; 99780 bracket closing the spacer stack; 3023b spacer plates; 2431 tile tying a row of clips
- **Mount:** Spacer brackets and the undersides of the clip plates or headlight bricks attach to a base; tiles give smooth tops. Up is -Y.
- **Adapt:** Lengthen with clips at 20 LDU pitch on both rows, keeping the 10 offset and 48 row spacing; swap clip types to change the wave shape.
- **Care:** Source link is dead (warning-link_404). The clips only nest; they grip nothing.

## Place it

```json
"assets": ["../../examples/techniques/0121-clip-wave-line/model.mpd"]

{"id": "clip-wave-line", "ref": "0121 - clip-plate-wave.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-400, 30, 80], "socket_axis": [0.0, 0.0, -0.999999]}}
```

Its colours: 4 Red, 25 Orange, 14 Yellow, 47 Trans_Clear. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0121 - clip-plate-wave.ldr` | result | Wave of clip plates in two tiled rows with its plate spacer. | `"on": {"socket_at": [-400, 30, 80], "socket_axis": [0.0, 0.0, -0.999999]}`; 2 undersides fit a host; keep X -20 to 160, Z -38 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0121 - clip-tile-wave.ldr` | variant | Wave of clip tiles mounted on headlight bricks, with spacer and tiles. | `"on": {"socket_at": [-400, 30, -16], "socket_axis": [0.0, 0.0, -0.999999]}`; 2 undersides fit a host; keep X -20 to 160, Z -49 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0121 - u-clip-thick-pairs.ldr` | variant | Wave sample with thick U-clip plates. | `"on": {"socket_at": [-210, 8, 138]}`; 2 undersides fit a host; keep X -30 to 20, Z -58 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0121 - c-clip-thin-pairs.ldr` | variant | Wave sample with thin C-clip plates. | `"on": {"socket_at": [-160, 8, 138]}`; 2 undersides fit a host; keep X -30 to 20, Z -58 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0121 - u-clip-thin-pairs.ldr` | variant | Wave sample with thin U-clip plates. | `"on": {"socket_at": [-130, 8, 138]}`; 2 undersides fit a host; keep X -10 to 40, Z -58 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0121 - rounded-clip-tile-pairs.ldr` | variant | Wave sample with rounded-tip clip tiles on headlight bricks. | `"on": {"socket_at": [-230, 13, 42]}`; 2 undersides fit a host |
| `0121 - notched-clip-tile-pairs.ldr` | variant | Wave sample with centre-notch clip tiles. | `"on": {"socket_at": [-150, -1, 0], "socket_axis": "-Z"}`; 2 undersides fit a host |
| `0121 - plain-clip-tile-pairs.ldr` | variant | Wave sample with plain clip tiles. | `"on": {"socket_at": [-120, -1, 0], "socket_axis": "-Z"}`; 2 undersides fit a host |
| `0121 - spacer-stack-view.ldr` | other view | The bracket and plate spacer turned to show its build. | – |
| `0121 - headlight-samples.ldr` | aid | Headlight brick shown alone from two sides. | – |

Source: [brick.camp 0121](https://brick.camp/entry/clip-wave-line/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0121",
 "title": "Interlocking clip rows forming a wavy line",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a wavy or scalloped decorative line. Two facing rows of clip parts are offset by half a stud so their open clips nest into a continuous wave. A sideways stack of plates between two brackets sets the distance between the rows.",
 "aliases": ["technique:0121"],
 "families": ["technique", "surfaces"],
 "subjects": ["wavy line", "scalloped border", "wave pattern", "ornamental trim", "chain like edge", "water ripples", "iron scrollwork", "squiggle decoration"],
 "techniques": [],
 "key_parts": ["15712", "2431", "3023b", "4070", "60897", "99780"],
 "section": "0121 - clip-plate-wave.ldr",
 "model": "examples/techniques/0121-clip-wave-line/model.mpd",
 "model_sha256": "41823bd1b258cdc6ee883cf37d4ee33d0671999c3236975298005c82ab06d7bc",
 "parts_digest": "69d54d560cfb13d5",
 "preview": "examples/techniques/0121-clip-wave-line/image.png",
 "source": "https://brick.camp/entry/clip-wave-line/"
}]
```
