# Stepped shingle roof of tiles on jumper-offset plates

![Stepped shingle roof of tiles on jumper-offset plates](image.png)

- **Need:** a low sloped roof or siding with overlapping shingles
- **How it works:** Rows of 1 x 6 plates step down one plate and forward one and a half studs, located by the centre stud of 1 x 2 jumpers over 2 x 2 and 1 x 2 plates. A 1 x 2 tile on every stud overhangs the next row, so the tiles read as shingles.
- **Numbers:** Row pitch 30 LDU forward and 8 LDU down (about 14.9 degrees). Tile columns 20 LDU apart, 6 wide (120 LDU). Tiles 40 LDU long, jittered a few LDU in depth.
- **Key parts:** 3794b jumper giving the half-stud offset between rows; 3666 1 x 6 plate carrying one row; 3069b tile used as a shingle; 3022 2 x 2 plate linking jumpers of neighbouring rows; 3023b 1 x 2 plate under the next jumpers
- **Mount:** Tiles close the top; the undersides of the lowest plates take studs from a roof frame. Up is -Y.
- **Adapt:** Add columns by lengthening the row plates; add rows by repeating the jumper unit, keeping 30 forward and 8 down. Vary tile colour and depth for weathering.
- **Care:** Each tile is held by one stud at its upper end; its lower half only lies on the row below.

## Place it

```json
"assets": ["../../examples/techniques/0114-tile-jumper-shingles/model.mpd"]

{"id": "tile-jumper-shingles", "ref": "0114 - tile-jumper-shingles.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [150, 40, -20]}}
```

Its colours: 4 Red, 14 Yellow. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0114 - tile-jumper-shingles.ldr` | result | Three rows of six tile shingles on their stepped jumper substructure. | `"on": {"socket_at": [150, 40, -20]}`; 4 undersides fit a host |
| `0114 - jumper-stepped-rows.ldr` | other view | The same substructure without tiles, showing the three stepped 1 x 6 plates. | – |
| `0114 - jumper-step-unit.ldr` | segment | Jumpers and plates underneath that make one repeated stepping unit. | `"on": {"socket_at": [-30, -16, 120]}`; 4 undersides fit a host |

Source: [brick.camp 0114](https://brick.camp/entry/tile-jumper-roof/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0114",
 "title": "Stepped shingle roof of tiles on jumper-offset plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a low sloped roof or siding with overlapping shingles. Rows of 1 x 6 plates step down one plate and forward one and a half studs, located by the centre stud of 1 x 2 jumpers over 2 x 2 and 1 x 2 plates. A 1 x 2 tile on every stud overhangs the next row, so the tiles read as shingles.",
 "aliases": ["technique:0114"],
 "families": ["technique", "surfaces"],
 "subjects": ["shingle roof", "cedar shingles siding", "overlapping roof tiles", "low pitch roof", "weathered wooden roof", "shallow sloped surface", "fishing shack wall", "half stud stepped rows"],
 "techniques": [],
 "key_parts": ["3022", "3023b", "3069b", "3666", "3794b"],
 "section": "0114 - tile-jumper-shingles.ldr",
 "model": "examples/techniques/0114-tile-jumper-shingles/model.mpd",
 "model_sha256": "8bef5fc3f696642726a5b05c1c31f3b4a5e70fcd3b3ea18bdebdce9ef75d0532",
 "parts_digest": "31e1d97313f99da0",
 "preview": "examples/techniques/0114-tile-jumper-shingles/image.png",
 "source": "https://brick.camp/entry/tile-jumper-roof/"
}]
```
