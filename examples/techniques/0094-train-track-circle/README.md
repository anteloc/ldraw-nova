# Full circle of sixteen curved train tracks

![Full circle of sixteen curved train tracks](image.png)

- **Need:** a large flat circle or closed loop of curved train track
- **How it works:** Sixteen curved 9V track pieces are laid end to end, each turned 22.5 degrees from the one before, so they close into a circle. The end connectors of each piece meet those of the next.
- **Numbers:** 16 pieces, 22.5 degrees each; radius about 800 LDU (40 studs) at the piece origins; neighbouring origins 312 LDU apart; overall 88 x 88 studs, 1 brick high.
- **Key parts:** 74747 curved 9V track, one sixteenth of the circle
- **Mount:** Lies flat with studs up on the sleepers; sleepers can rest on plates or be left loose. The sleeper studs are free for details.
- **Adapt:** Use a part of the circle for a curve (4 pieces give 90 degrees). The radius is fixed by the part; keep 22.5 degrees per piece.
- **Care:** Positions are rounded, so exact stud grid attachment around the circle is only approximate. The track ends are not joints that the checks recognise.

## Place it

```json
"assets": ["../../examples/techniques/0094-train-track-circle/model.mpd"]

{"id": "train-track-circle", "ref": "0094 - track-circle.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 8, -10]}}
```

Its colours: 72 Dark_Bluish_Grey. Add `"recolour": {"72": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0094 - track-circle.ldr` | result | closed circle of sixteen curved tracks lying flat | `"on": {"socket_at": [-10, 8, -10]}`; 12 undersides fit a host; keep X -870 to 893, Z -1671 to 92 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `74747.dat` | segment | one curved track piece shown tilted in the middle of the ring | a part: `part 74747` lists its studs and undersides |

Source: [brick.camp 0094](https://brick.camp/entry/train-track-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0094",
 "title": "Full circle of sixteen curved train tracks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a large flat circle or closed loop of curved train track. Sixteen curved 9V track pieces are laid end to end, each turned 22.5 degrees from the one before, so they close into a circle. The end connectors of each piece meet those of the next.",
 "aliases": ["technique:0094"],
 "families": ["technique", "rings"],
 "subjects": ["big circle", "curved railway loop", "large ring on the ground", "round track layout", "huge circular outline", "22.5 degree curve", "circular arena edge"],
 "techniques": ["stud turn 6", "stud turn 11", "stud turn 17", "stud turn 23", "stud turn 28", "stud turn 34", "stud turn 39", "stud turn 45", "circle"],
 "key_parts": ["74747"],
 "section": "0094 - track-circle.ldr",
 "model": "examples/techniques/0094-train-track-circle/model.mpd",
 "model_sha256": "0cc0f272b701c4f5bc411d6ad65ae8a3f25cd91973ee7823ab8f839680fe9934",
 "parts_digest": "a9c211ffa48086ff",
 "preview": "examples/techniques/0094-train-track-circle/image.png",
 "source": "https://brick.camp/entry/train-track-ring/"
}]
```
