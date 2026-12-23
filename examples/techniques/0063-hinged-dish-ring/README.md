# Wheel of 18 overlapping dishes on locking hinges

![Wheel of 18 overlapping dishes on locking hinges](image.png)

- **Need:** a huge ring or torus of overlapping round dishes
- **How it works:** Each 8 x 8 dish is clamped between two dual finger hinge plates on top and two single finger hinge plates underneath. The fingers of one unit lock into those of the next, each hinge bent 20 degrees, so 18 units close into a wheel with the discs overlapping like scales.
- **Numbers:** 18 units at 20 degrees, 5 parts each, 90 parts; hinge plates 16 LDU apart through the dish; dish origins about 180 LDU from the ring centre; dish 160 across; outer size about 54 plates, 8 studs thick.
- **Key parts:** 3961 inverted 8 x 8 dish with solid studs, the visible scale of each unit; 44302a dual finger locking hinge plates on top of each dish; 44301a single finger locking hinge plates under each dish
- **Mount:** No free studs are offered on purpose; attach through an extra hinge or swap a hinge plate for a longer one. The ring stands upright with its axis horizontal.
- **Adapt:** Change the number of units and set each hinge to 360 divided by that number; the dual finger plates go on top.
- **Care:** Neighbouring dishes sit about 62 LDU apart although 160 wide, so their rims appear to cross. The author says the two finger hinges must go on top.

## Place it

```json
"assets": ["../../examples/techniques/0063-hinged-dish-ring/model.mpd"]

{"id": "hinged-dish-ring", "ref": "0063 - hinged-dish-ring.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 125 Spud_Orange, 25 Orange, 14 Yellow. Add `"recolour": {"125": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0063 - hinged-dish-ring.ldr` | result | Closed upright ring of eighteen orange and yellow dishes. | see Mount: no free stud or underside that a host can reach |
| `0063 - dish-unit-apart.ldr` | exploded view | One unit apart: clear dish, dual finger plates above, single finger plates below. | – |

Source: [brick.camp 0063](https://brick.camp/entry/dish-8x8-hinged-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0063",
 "title": "Wheel of 18 overlapping dishes on locking hinges",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a huge ring or torus of overlapping round dishes. Each 8 x 8 dish is clamped between two dual finger hinge plates on top and two single finger hinge plates underneath. The fingers of one unit lock into those of the next, each hinge bent 20 degrees, so 18 units close into a wheel with the discs overlapping like scales.",
 "aliases": ["technique:0063"],
 "families": ["technique", "rings"],
 "subjects": ["ring of dishes", "giant circular portal", "space station torus", "scales or shingles in a circle", "wreath shape", "huge wheel from round discs", "stargate ring", "18 sided circle with hinges"],
 "techniques": ["polygon 18", "circle"],
 "key_parts": ["3961", "44301a", "44302a"],
 "section": "0063 - hinged-dish-ring.ldr",
 "model": "examples/techniques/0063-hinged-dish-ring/model.mpd",
 "model_sha256": "510c602d4f2d7d9a09a50b393eecdbfe4c3d5c758088afc22d7d353434a046f7",
 "parts_digest": "0141d0b255a15725",
 "preview": "examples/techniques/0063-hinged-dish-ring/image.png",
 "source": "https://brick.camp/entry/dish-8x8-hinged-ring/"
}]
```
