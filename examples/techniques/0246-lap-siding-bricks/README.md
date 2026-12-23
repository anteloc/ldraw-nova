# Lap siding panel from rolled sideways bricks

![Lap siding panel from rolled sideways bricks](image.png)

- **Need:** Clapboard or ridged plank texture for a wall or roof
- **How it works:** Six stacks of four 1x1 bricks run sideways from a 1x6 plate on edge and are capped by a 1x6 tile. Each brick is rolled about 5 degrees on its stud, so its face slants and each row steps over the next like lap siding.
- **Numbers:** Roll about 5 degrees; step about 1.7 LDU every 20 LDU; 6 rows of 4 bricks at 24 LDU brick pitch; 112 x 120 LDU (14 plates by 6 studs), 20 LDU thick.
- **Key parts:** 3005 1x1 brick stacked sideways and rolled on its stud; 3666 1x6 end plate giving six sideways studs; 6636 1x6 end tile closing the stacks
- **Mount:** A panel 1 stud thick with horizontal studs: frame it between walls or attach it through the end strips. The end plate's underside is free; the bricks have no free studs.
- **Adapt:** Lengthen stacks with more bricks and widen with longer end strips; keep every brick rolled the same way by about 5 degrees.
- **Care:** The roll uses part tolerance and neighbouring rows overlap very slightly. Rows are tied only by the two end strips.

## Place it

```json
"assets": ["../../examples/techniques/0246-lap-siding-bricks/model.mpd"]

{"id": "lap-siding-bricks", "ref": "0246.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-56.385, -10, 10], "socket_axis": "-X"}}
```

Its colours: 19 Tan, 15 White. Add `"recolour": {"19": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0246.ldr` | result | Panel of sideways brick stacks, all rolled alike, between two white end strips. | `"on": {"socket_at": [-56.385, -10, 10], "socket_axis": "-X"}`; 6 undersides fit a host |

Source: [brick.camp 0246](https://brick.camp/entry/jagged-1x1-bricks/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0246",
 "title": "Lap siding panel from rolled sideways bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Clapboard or ridged plank texture for a wall or roof. Six stacks of four 1x1 bricks run sideways from a 1x6 plate on edge and are capped by a 1x6 tile. Each brick is rolled about 5 degrees on its stud, so its face slants and each row steps over the next like lap siding.",
 "aliases": ["technique:0246"],
 "families": ["technique", "surfaces"],
 "subjects": ["lap siding wall", "clapboard planks", "ridged roof", "sawtooth surface", "wooden house wall texture", "shingles", "rolled bricks sideways"],
 "techniques": [],
 "key_parts": ["3005", "3666", "6636"],
 "section": "0246.ldr",
 "model": "examples/techniques/0246-lap-siding-bricks/model.mpd",
 "model_sha256": "ebc1b4e306515dcded952705de1b98c23d0e85f5a16aac5ab7a85ad987b7b298",
 "parts_digest": "7952bbfbfbce151b",
 "preview": "examples/techniques/0246-lap-siding-bricks/image.png",
 "source": "https://brick.camp/entry/jagged-1x1-bricks/"
}]
```
