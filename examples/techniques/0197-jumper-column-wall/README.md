# Jumper plate wall with half-stud interlocking columns

![Jumper plate wall with half-stud interlocking columns](image.png)

- **Need:** thin brick-textured wall that looks the same from both sides
- **How it works:** The wall is a row of single-stud columns, each a stack of alternating 1 x 2 and 2 x 2 jumper plates joined by their centre studs. Neighbouring columns stand 30 LDU apart with the alternation reversed, so the wide plates of one nest between the narrow plates of the next and both faces show small staggered bricks.
- **Numbers:** Column pitch 30 LDU (1.5 studs); 5 columns of 9 plates, 45 parts. 2 studs thick, 72 LDU high. Layers alternate between 7 and 8 studs long, so each end is toothed by 10 LDU.
- **Key parts:** 15573 1 x 2 jumper, the narrow layer of a column; 87580 2 x 2 jumper, the wide layer of a column
- **Mount:** The column bases form a flat 2 by 7 stud underside on the normal grid; five centre studs on top, 30 LDU apart. Upright is as shown.
- **Adapt:** Add columns at 30 LDU pitch, alternating which plate size starts; add pairs of plates for height. The 30 LDU pitch and the alternation must stay.
- **Care:** Columns are not studded to each other and each plate hangs on one stud, so tie the bottom and top of the columns to the model.

## Place it

```json
"assets": ["../../examples/techniques/0197-jumper-column-wall/model.mpd"]

{"id": "jumper-column-wall", "ref": "0197.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-70, 24, -30]}}
```

Its colours: 19 Tan. Add `"recolour": {"19": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0197.ldr` | result | Wall of five interleaved jumper-plate columns. | `"on": {"socket_at": [-70, 24, -30]}`; 14 undersides fit a host |

Source: [brick.camp 0197](https://brick.camp/entry/jumper-1x2-jumper-2x2-wall/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0197",
 "title": "Jumper plate wall with half-stud interlocking columns",
 "kind": "technique",
 "scope": "construction",
 "lesson": "thin brick-textured wall that looks the same from both sides. The wall is a row of single-stud columns, each a stack of alternating 1 x 2 and 2 x 2 jumper plates joined by their centre studs. Neighbouring columns stand 30 LDU apart with the alternation reversed, so the wide plates of one nest between the narrow plates of the next and both faces show small staggered bricks.",
 "aliases": ["technique:0197"],
 "families": ["technique", "surfaces"],
 "subjects": ["thin wall with brick texture", "half stud offset wall", "wall that looks good from both sides", "stacked jumper plates", "masonry pattern without bricks", "fence or garden wall", "stone wall texture in small scale"],
 "techniques": [],
 "key_parts": ["15573", "87580"],
 "section": "0197.ldr",
 "model": "examples/techniques/0197-jumper-column-wall/model.mpd",
 "model_sha256": "8886f24df4d8590218c4bc624e8e313579fa25900b35314bb2bdf305d4916ab9",
 "parts_digest": "3acc67b7d5771bca",
 "preview": "examples/techniques/0197-jumper-column-wall/image.png",
 "source": "https://brick.camp/entry/jumper-1x2-jumper-2x2-wall/"
}]
```
