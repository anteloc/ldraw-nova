# Oval mudguard rim from two sideways car arches

![Oval mudguard rim from two sideways car arches](image.png)

- **Need:** a small oval rim or rounded end shape, such as a hatch or fender
- **How it works:** Two car mudguard arches lie flat, studs plugged into the upright faces of two 2 x 2 up brackets set back to back, so their curves face opposite ways and form an oval. A 2 x 4 plate under the brackets joins the halves.
- **Numbers:** About 100 long x 80 wide x 64 tall LDU (5 x 4 studs, 8 plates); arches turned 90 degrees to lie horizontal; bracket origins 39.35 LDU apart and arch origins 79.35; 2 mudguards per loop.
- **Key parts:** 50745 half of the oval, mounted on its side; 3956 upright stud face that holds each arch; 3004 filler joined to the arch inside the loop; 3023b spacer behind the filler brick; 3020 base plate joining both halves
- **Mount:** The underside of the 2 x 4 plate is free for mounting, arches on top. The outer faces of the brackets show free studs at both ends.
- **Adapt:** Lengthen with a longer base plate and straight sections between the two halves. Recolour the arches to match a hull or body.
- **Care:** Bracket spacing in the model is 39.35 rather than 40 LDU. The source says the gap between the arches is not completely closed, only close.

## Place it

```json
"assets": ["../../examples/techniques/0091-oval-mudguard-loop/model.mpd"]

{"id": "oval-mudguard-loop", "ref": "0091 - oval-mudguard-loop.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [109.932, 16.018, 90.348]}}
```

Its colours: 25 Orange, 72 Dark_Bluish_Grey, 71 Light_Bluish_Grey, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0091 - oval-mudguard-loop.ldr` | result | Assembled oval: two arches on brackets over a 2 x 4 plate. | `"on": {"socket_at": [109.932, 16.018, 90.348]}`; 8 undersides fit a host |
| `0091 - mudguard-oval-exploded.ldr` | exploded view | The same parts pulled apart along the long axis. | – |

Source: [brick.camp 0091](https://brick.camp/entry/vehicle-mudguard-arch-oval/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0091",
 "title": "Oval mudguard rim from two sideways car arches",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small oval rim or rounded end shape, such as a hatch or fender. Two car mudguard arches lie flat, studs plugged into the upright faces of two 2 x 2 up brackets set back to back, so their curves face opposite ways and form an oval. A 2 x 4 plate under the brackets joins the halves.",
 "aliases": ["technique:0091"],
 "families": ["technique", "rings"],
 "subjects": ["oval shape top view", "rounded hatch rim", "car fender technique", "round porthole in a hull", "stadium shape ring", "cockpit opening surround", "wheel arch sideways", "bathtub or boat tub rim"],
 "techniques": ["ellipse"],
 "key_parts": ["3004", "3020", "3023b", "3956", "50745"],
 "section": "0091 - oval-mudguard-loop.ldr",
 "model": "examples/techniques/0091-oval-mudguard-loop/model.mpd",
 "model_sha256": "39f892c50ace3f4ba29f9d0abd31bc617cd5554581cfe2c452c99519b8a6481a",
 "parts_digest": "5ca3a09fd4adcfb2",
 "preview": "examples/techniques/0091-oval-mudguard-loop/image.png",
 "source": "https://brick.camp/entry/vehicle-mudguard-arch-oval/"
}]
```
