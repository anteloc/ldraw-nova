# Studs up and down around a 3 x 3 connector block

![Studs up and down around a 3 x 3 connector block](image.png)

- **Need:** studs on top and bottom around a Technic connector with side holes
- **How it works:** Four half pins go into vertical holes of the Technic connector block, two from above and two from below, with their stud ends sticking out. A 3 x 3 plate presses onto each pair, the lower one upside down, so studs face both up and down while the block keeps its side holes.
- **Numbers:** Studs tilted 180 degrees on the lower face. Plates 3 x 3 (60 x 60 LDU). Assembled height 36 LDU between plate faces: 8 + 20 + 8. Top pins sit 20 LDU from the centre along one axis, bottom pins 20 LDU from the centre along the other.
- **Key parts:** 39793 3 x 3 connector block whose vertical holes take the pins and whose side holes stay free; 4274 half pin: pin end in the block, stud end holds a plate; 11212 3 x 3 plate, one facing up and one facing down
- **Mount:** Nine studs face up and nine face down. The sideways holes of the connector block are free for pins and axles. Either plate can be the top.
- **Adapt:** Swap the plates for other plates that accept the pin studs at the same places. Keep two pins per face and the 36 LDU stack height, which is not a whole number of bricks.
- **Care:** Each plate is held by only two half-pin studs.

## Place it

```json
"assets": ["../../examples/techniques/0207-double-sided-block/model.mpd"]

{"id": "double-sided-block", "ref": "0207 - double-sided-block.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [37.5, -26, 37.5]}}
```

Its colours: 1 Blue, 14 Yellow, 7 Light_Grey. Add `"recolour": {"1": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0207 - double-sided-block.ldr` | result | Assembled block with a plate facing up and a plate facing down. | `"under": {"stud_at": [37.5, -26, 37.5]}`; 9 studs fit a host |
| `0207 - pulled-apart-block.ldr` | exploded view | The same parts with both plates lifted off to show the half pins. | – |

Source: [brick.camp 0207](https://brick.camp/entry/connector-beam-3x3-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0207",
 "title": "Studs up and down around a 3 x 3 connector block",
 "kind": "technique",
 "scope": "construction",
 "lesson": "studs on top and bottom around a Technic connector with side holes. Four half pins go into vertical holes of the Technic connector block, two from above and two from below, with their stud ends sticking out. A 3 x 3 plate presses onto each pair, the lower one upside down, so studs face both up and down while the block keeps its side holes.",
 "aliases": ["technique:0207"],
 "families": ["technique", "directions"],
 "subjects": ["studs on both sides", "upside down building", "bottom facing studs", "SNOT core with pin holes", "Technic to system adapter", "reverse stud direction", "3 x 3 double sided plate"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["11212", "39793", "4274"],
 "section": "0207 - double-sided-block.ldr",
 "model": "examples/techniques/0207-double-sided-block/model.mpd",
 "model_sha256": "f3899bd0ee2600818b2134e813cd0cf6caa44b797c73cfffa47f56e841d851aa",
 "parts_digest": "b767b3d5fa1f59d7",
 "preview": "examples/techniques/0207-double-sided-block/image.png",
 "source": "https://brick.camp/entry/connector-beam-3x3-snot/"
}]
```
