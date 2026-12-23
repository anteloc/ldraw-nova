# Twelve-tooth Technic escapement wheel from two spoke layers

![Twelve-tooth Technic escapement wheel from two spoke layers](image.png)

- **Need:** a 12-spoke star or clock escapement wheel on an axle
- **How it works:** Two pairs of wedge-belt wheels (4185a) on one axle hold six 3/4 pins each, and each pin passes into the inner end of a toggle joint spoke (32126). Each spoke carries a radial 3L axle with a cross block (6536) and a tangential half-width beam (2825) as the tooth. The two six-spoke layers are turned 30 degrees to each other, giving 12.
- **Numbers:** 12 teeth, 30 degree pitch (60 within a layer); layers 20 LDU apart in z (-16 and -36); pins at radius 20, cross blocks at 60, beams at 80 LDU; size 11 x 11 x 4 studs; 77 parts
- **Key parts:** 4185a hub discs whose six holes set the 60 degree spacing; 32002 3/4 pins locking spokes to the hubs; 32126 spokes; 4519 radial axle extending each spoke; 6536 cross block on the radial axle; 2825 tangential beam forming the tooth; 3673 pin in each cross block's pin hole; 3706 6L central axle
- **Mount:** The wheel lies in the x-y plane and turns on the 3706 axle along z through (0,0); put that axle in a host Technic hole. Leave clearance for a radius of about 110 LDU and about 80 LDU of depth.
- **Adapt:** One layer alone gives a 6-tooth wheel. Change axle and beam lengths to resize the teeth, keeping spokes on the six hub holes.

## Place it

```json
"assets": ["../../examples/techniques/0200-escapement-wheel/model.mpd"]

{"id": "escapement-wheel", "ref": "0200.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 7 Light_Grey, 0 Black, 14 Yellow, 4 Red. Add `"recolour": {"7": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0200.ldr` | result | Two layers of six spokes on wedge-belt wheels around one axle, giving twelve teeth. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0200](https://brick.camp/entry/technic-escapement-wheel/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0200",
 "title": "Twelve-tooth Technic escapement wheel from two spoke layers",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a 12-spoke star or clock escapement wheel on an axle. Two pairs of wedge-belt wheels (4185a) on one axle hold six 3/4 pins each, and each pin passes into the inner end of a toggle joint spoke (32126). Each spoke carries a radial 3L axle with a cross block (6536) and a tangential half-width beam (2825) as the tooth. The two six-spoke layers are turned 30 degrees to each other, giving 12.",
 "aliases": ["technique:0200"],
 "families": ["technique", "mechanisms"],
 "subjects": ["escapement wheel", "clock mechanism", "12 spoke wheel", "star wheel", "pendulum clock gear", "30 degree spacing", "Technic ratchet", "clock wheel", "ratchet", "gear with pointed teeth"],
 "techniques": ["polygon 12", "star 12"],
 "key_parts": ["2825", "32002", "32126", "3673", "3706", "4185a", "4519", "6536"],
 "section": "0200.ldr",
 "model": "examples/techniques/0200-escapement-wheel/model.mpd",
 "model_sha256": "8cce3944ef04b173d5f0fb50f1d6db60d51b046b91c7edb918ffcd4e4af3e2bc",
 "parts_digest": "ed1a66cad9c3da4a",
 "preview": "examples/techniques/0200-escapement-wheel/image.png",
 "source": "https://brick.camp/entry/technic-escapement-wheel/"
}]
```
