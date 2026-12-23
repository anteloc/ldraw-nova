# Windmill sails on a round hub facing sideways

![Windmill sails on a round hub facing sideways](image.png)

- **Need:** diagonal windmill sails mounted on the front of a wall
- **How it works:** Four round corner bricks on their sides make a ring whose studs face forward, and a 2 x 4 plate on each quarter is turned 45 degrees to form an X of sails. The ring sits around the end of a 2 x 4 plate that sticks 40 LDU out of the wall, which serves as its axle.
- **Numbers:** Sails at 45 degrees, four at 90 degrees apart, each 2 x 4 with centre 60 LDU from the hub centre. Ring 4 x 4 studs (80 LDU) with a 2 stud wide hole. The X spans about 170 x 170 LDU.
- **Key parts:** 3063b quarter-round brick; four form the ring hub; 3020 sail plates, and the plate projecting from the wall as axle
- **Mount:** Build a 2 x 4 plate into the wall so 40 LDU of it projects, then slide the hub over it. The sail studs face forward and are free.
- **Adapt:** Use longer or narrower plates for bigger or lighter sails; each must still catch the hub studs. Keep the plate 2 studs wide to suit the ring hole.
- **Care:** The hub only rests on the axle plate with no stud joint, and its back comes about 2 LDU into the wall face.

## Place it

```json
"assets": ["../../examples/techniques/0211-windmill-sails/model.mpd"]

{"id": "windmill-sails", "ref": "0211 - sails-and-hub.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-13.359, -86.402, -17.644], "socket_axis": "+Z", "roll": 45.0}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0211 - sails-and-hub.ldr` | result | Ring hub of four quarter bricks carrying four diagonal plate sails. | `"on": {"socket_at": [-13.359, -86.402, -17.644], "socket_axis": "+Z", "roll": 45.0}`; 8 undersides fit a host; keep X -50 to 30, Z -10 to 70 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0211 - clear-wall.ldr` | aid | See-through wall holding the projecting axle plate. | – |

Source: [brick.camp 0211](https://brick.camp/entry/1960s-windmill-hub/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0211",
 "title": "Windmill sails on a round hub facing sideways",
 "kind": "technique",
 "scope": "construction",
 "lesson": "diagonal windmill sails mounted on the front of a wall. Four round corner bricks on their sides make a ring whose studs face forward, and a 2 x 4 plate on each quarter is turned 45 degrees to form an X of sails. The ring sits around the end of a 2 x 4 plate that sticks 40 LDU out of the wall, which serves as its axle.",
 "aliases": ["technique:0211"],
 "families": ["technique", "angles"],
 "subjects": ["windmill", "propeller", "X shaped blades", "fan on a wall", "rotating sails", "diagonal cross", "vintage windmill wings"],
 "techniques": ["stud tilt 90", "stud turn", "star 4"],
 "key_parts": ["3020", "3063b"],
 "section": "0211 - sails-and-hub.ldr",
 "model": "examples/techniques/0211-windmill-sails/model.mpd",
 "model_sha256": "b2d7be67b92a64b3459ef228f626424954367c90ab749dea18e0c233e3a312d9",
 "parts_digest": "b143e217cf99a58d",
 "preview": "examples/techniques/0211-windmill-sails/image.png",
 "source": "https://brick.camp/entry/1960s-windmill-hub/"
}]
```
