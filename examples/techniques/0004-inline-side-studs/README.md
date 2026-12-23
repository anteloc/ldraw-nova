# Turn studs sideways and reverse them in one line

![Turn studs sideways and reverse them in one line](image.png)

- **Need:** I need studs up, down and sideways along one thin straight strip
- **How it works:** An up bracket and a down (inverted) bracket sit end to end, so their 1x2 plates share one layer with studs facing opposite ways. Both upright flanges end up in one plane facing the same side. A 1x4 or 2x4 plate fits stud-in-tube across both flanges and ties them together.
- **Numbers:** Studs tilted 90 and 180 deg. Bracket origins are 40 LDU apart along the strip and 8 LDU apart along the plate stud axis, because one bracket is flipped. Overall 4 x 2 x 1 studs listed (80 LDU long). The 1x4 tie suits the 1x2-1x2 pair; the 2x4 tie suits the 1x2-2x2 pair. 3 parts per assembly.
- **Key parts:** 99781 1x2-1x2 down bracket, one half (narrow version); 99780 1x2-1x2 up bracket, other half (narrow version); 3710 1x4 plate tying the two narrow brackets; 44728 1x2-2x2 down bracket, one half (wide version); 99207 1x2-2x2 up bracket, other half (wide version); 3020 2x4 plate tying the two wide brackets
- **Mount:** Use the free studs of the two 1x2 bracket plates (one pair faces one way, the other pair the opposite way) or their undersides. The tie plate also offers studs, 90 deg to both. In the model the assembly is stored on its side: the strip's long axis is world Y and the tie plate studs face -Z (items 0-2 and 6-8).
- **Adapt:** Pick the 1x2-1x2 pair for a 1-row side face or the 1x2-2x2 pair for a 2-row side face. The tie can be a longer plate or part of a larger sideways wall.

## Place it

```json
"assets": ["../../examples/techniques/0004-inline-side-studs/model.mpd"]

{"id": "inline-side-studs", "ref": "0004 - narrow-inline.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [98.369, -102.414, 49.145], "socket_axis": "-X"}}
```

Its colours: 14 Yellow, 25 Orange, 47 Trans_Clear. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0004 - narrow-inline.ldr` | result | 99780 and 99781 end to end, flanges bridged by a clear 1x4 plate. | `"on": {"socket_at": [98.369, -102.414, 49.145], "socket_axis": "-X"}`; 2 undersides fit a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0004 - narrow-inline-turned.ldr` | other view | Same narrow assembly turned 45 deg about the vertical, to show another side. | – |
| `0004 - wide-inline.ldr` | result | 44728 and 99207 end to end, flanges bridged by a clear 2x4 plate. | `"on": {"socket_at": [-13.631, -102.414, -50.855], "socket_axis": "-X"}`; 2 undersides fit a host; other parts reach 4 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0004 - wide-inline-turned.ldr` | other view | Same wide assembly turned 45 deg about the vertical, to show another side. | – |
| `0004 - loose-brackets.ldr` | aid | The four bracket types shown singly, as a parts legend. | – |

Source: [brick.camp 0004](https://brick.camp/entry/bracket-inline-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0004",
 "title": "Turn studs sideways and reverse them in one line",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I need studs up, down and sideways along one thin straight strip. An up bracket and a down (inverted) bracket sit end to end, so their 1x2 plates share one layer with studs facing opposite ways. Both upright flanges end up in one plane facing the same side. A 1x4 or 2x4 plate fits stud-in-tube across both flanges and ties them together.",
 "aliases": ["technique:0004"],
 "families": ["technique", "directions"],
 "subjects": ["inline SNOT", "brackets end to end", "studs up and down", "reverse stud direction", "bracket joint", "thin SNOT strip", "double sided studs", "studs left and right in one line", "thin wall with studs on both faces"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["3020", "3710", "44728", "99207", "99780", "99781"],
 "section": "0004 - narrow-inline.ldr",
 "model": "examples/techniques/0004-inline-side-studs/model.mpd",
 "model_sha256": "90858caf506c778f875b446cbe5b4ae3c4becf85d5c81cddd6221c1219f194c4",
 "parts_digest": "c34db51813be1f93",
 "preview": "examples/techniques/0004-inline-side-studs/image.png",
 "source": "https://brick.camp/entry/bracket-inline-snot/"
}]
```
