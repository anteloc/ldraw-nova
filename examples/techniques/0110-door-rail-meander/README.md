# Greek key band from interlocking door rail plates

![Greek key band from interlocking door rail plates](image.png)

- **Need:** A narrow ornamental meander border or frieze
- **How it works:** 1x2 plates stand on edge, alternating door rail plates and plain plates, in two facing rows. The second row is turned round and shifted one plate, so the rails from both sides interleave across the gap and draw a meander.
- **Numbers:** repeat pitch 16 LDU (two plates); second row shifted 8 LDU; rows 30 LDU apart, 10 LDU gap between plate bodies; band 50 LDU wide and 40 LDU high without end plates.
- **Key parts:** 32028 plate with door rail that makes each arm of the pattern; 3023b spacer plate between rail plates; 3794b jumpers closing the end of the shorter row; 3020 2x4 end plate tying both rows
- **Mount:** Plates stand on edge with studs toward +X, stacked along X. The end plates give studs and undersides for fixing the bar into a model; the rail pattern faces up (-Y).
- **Adapt:** Lengthen by adding pairs of one rail plate and one plain plate to each row at 16 LDU pitch; keep the one plate shift between rows.

## Place it

```json
"assets": ["../../examples/techniques/0110-door-rail-meander/model.mpd"]

{"id": "door-rail-meander", "ref": "0110 - door-rail-meander.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-184.636, -51.515, 34.452], "socket_axis": "-X"}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0110 - door-rail-meander.ldr` | result | Two rows of alternating plates with interleaved rails, far end pulled apart | `"on": {"socket_at": [-184.636, -51.515, 34.452], "socket_axis": "-X"}`; 8 undersides fit a host |
| `0110 - meander-profile.ldr` | other view | Both rows in black, turned to show the meander outline flat on | – |

Source: [brick.camp 0110](https://brick.camp/entry/plate-doorrail-pattern/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0110",
 "title": "Greek key band from interlocking door rail plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A narrow ornamental meander border or frieze. 1x2 plates stand on edge, alternating door rail plates and plain plates, in two facing rows. The second row is turned round and shifted one plate, so the rails from both sides interleave across the gap and draw a meander.",
 "aliases": ["technique:0110"],
 "families": ["technique", "surfaces"],
 "subjects": ["greek key border", "meander frieze", "ancient temple ornament", "interlocking T pattern", "decorative trim strip", "cornice detail", "zigzag labyrinth band", "sideways plate pattern"],
 "techniques": [],
 "key_parts": ["3020", "3023b", "32028", "3794b"],
 "section": "0110 - door-rail-meander.ldr",
 "model": "examples/techniques/0110-door-rail-meander/model.mpd",
 "model_sha256": "2f7987ae95c249fd65c23f738c30e69e22618222165e0232e78a9cbc93ccfd52",
 "parts_digest": "664788fc7f11fe97",
 "preview": "examples/techniques/0110-door-rail-meander/image.png",
 "source": "https://brick.camp/entry/plate-doorrail-pattern/"
}]
```
