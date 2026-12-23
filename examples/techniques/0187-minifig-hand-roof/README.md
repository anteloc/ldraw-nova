# Field of minifig hands pushed into a plate underside

![Field of minifig hands pushed into a plate underside](image.png)

- **Need:** textured roof or thatch of rows of small round rods
- **How it works:** A 4x4 plate is turned over and minifig hands are pushed into its underside by their round grip end, 16 where studs would sit and 9 more in the tubes between. All wrist pins point the same way, making rows of little rods.
- **Numbers:** 25 hands on a 4x4 plate (80x80 LDU). Staggered grid: 4x4 plus 3x3, each at 20 LDU pitch, offset from each other by 10 LDU. Hands tilted 15 degrees.
- **Key parts:** 3820 minifig hand: round end plugs into the underside, wrist pin forms the texture; 3031 4x4 plate turned upside down as the base
- **Mount:** The plate's studs face down, so it sits on any 4x4 stud area; the hands face up as the visible surface.
- **Adapt:** For another square plate of NxN studs, use NxN hands plus (N-1)x(N-1) in the tubes.
- **Care:** Front pins overhang the plate edge, so neighbouring panels may need a gap.

## Place it

```json
"assets": ["../../examples/techniques/0187-minifig-hand-roof/model.mpd"]

{"id": "minifig-hand-roof", "ref": "0187.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-70, 13, 97.048], "stud_axis": "+Y"}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0187.ldr` | result | Upside-down 4x4 plate filled with 25 hands, all pins pointing one way. | `"under": {"stud_at": [-70, 13, 97.048], "stud_axis": "+Y"}`; 16 studs fit a host |

Source: [brick.camp 0187](https://brick.camp/entry/minifig-hands-on-plate/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0187",
 "title": "Field of minifig hands pushed into a plate underside",
 "kind": "technique",
 "scope": "construction",
 "lesson": "textured roof or thatch of rows of small round rods. A 4x4 plate is turned over and minifig hands are pushed into its underside by their round grip end, 16 where studs would sit and 9 more in the tubes between. All wrist pins point the same way, making rows of little rods.",
 "aliases": ["technique:0187"],
 "families": ["technique", "surfaces"],
 "subjects": ["roof tile texture", "thatched roof detail", "log or pipe roof", "minifig hand greebling", "dense spiky surface", "upside down plate texture", "barbed or scaled surface"],
 "techniques": [],
 "key_parts": ["3031", "3820"],
 "section": "0187.ldr",
 "model": "examples/techniques/0187-minifig-hand-roof/model.mpd",
 "model_sha256": "6e14913af1e17fbd07175a0092071af1fa69700fe1224b03cfa5ae0a74a41801",
 "parts_digest": "f28b42878d5ff8c9",
 "preview": "examples/techniques/0187-minifig-hand-roof/image.png",
 "source": "https://brick.camp/entry/minifig-hands-on-plate/"
}]
```
