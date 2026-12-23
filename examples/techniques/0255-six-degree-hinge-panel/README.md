# Six degree tilt using a recessed headlight stud

![Six degree tilt using a recessed headlight stud](image.png)

- **Need:** a panel leaning just a few degrees off vertical
- **How it works:** Two hinge bases are mounted sideways, the upper one on the studs of a 1 x 2 brick with side studs and the lower one on two headlight bricks, whose studs sit 4 LDU further back. The two hinge tops and the plate across them therefore lean by the angle of 4 LDU over 40 LDU.
- **Numbers:** Tilt 6 degrees from vertical (studs face forward and slightly down); 4 LDU depth step over 40 LDU between hinge centres; core 40 LDU wide and 64 LDU high.
- **Key parts:** 4070 headlight bricks giving the recessed lower studs; 11211 1 x 2 brick with two side studs for the upper hinge; 3937 hinge bases mounted sideways; 6134 hinge tops that carry the panel; 3710 1 x 4 plate forming the leaning panel; 3023b two plates spacing the two hinge levels
- **Mount:** Build the headlight bricks onto studs below; the black brick on top has 2 free studs. The leaning plate has 4 free studs facing forward.
- **Adapt:** The angle is atan(depth step / hinge spacing): keep the 4 LDU recess and change the plates between the hinges for other small angles. Widen with more columns side by side.
- **Care:** The angle comes from the two different depths, so both hinges must be joined to the same panel.

## Place it

```json
"assets": ["../../examples/techniques/0255-six-degree-hinge-panel/model.mpd"]

{"id": "six-degree-hinge-panel", "ref": "0255.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, -16, 10]}}
```

Its colours: 14 Yellow, 25 Orange, 1 Blue, 19 Tan, 0 Black. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0255.ldr` | result | Brick stack with two sideways hinges holding a plate at a slight lean. | `"on": {"socket_at": [-10, -16, 10]}`; 2 undersides fit a host; other parts reach 17.5 LDU past it, so join through 3 stacked 1 x 1 round plates (85861) |

Source: [brick.camp 0255](https://brick.camp/entry/slightly-angled-hinges/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0255",
 "title": "Six degree tilt using a recessed headlight stud",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a panel leaning just a few degrees off vertical. Two hinge bases are mounted sideways, the upper one on the studs of a 1 x 2 brick with side studs and the lower one on two headlight bricks, whose studs sit 4 LDU further back. The two hinge tops and the plate across them therefore lean by the angle of 4 LDU over 40 LDU.",
 "aliases": ["technique:0255"],
 "families": ["technique", "angles"],
 "subjects": ["slightly angled wall", "small slope angle", "leaning armour plate", "6 degree tilt", "walker leg armour", "raked windscreen", "tapered tower side", "subtle angle panel"],
 "techniques": ["stud tilt 6", "stud tilt 96"],
 "key_parts": ["11211", "3023b", "3710", "3937", "4070", "6134"],
 "section": "0255.ldr",
 "model": "examples/techniques/0255-six-degree-hinge-panel/model.mpd",
 "model_sha256": "d61d9e3b66e70dd05da5896a58afd7cd4b394fc4d1bc98ad92438d8b5dbfa8aa",
 "parts_digest": "22312d80bd971f17",
 "preview": "examples/techniques/0255-six-degree-hinge-panel/image.png",
 "source": "https://brick.camp/entry/slightly-angled-hinges/"
}]
```
