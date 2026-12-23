# Round wall ring from alternating wedge bricks

![Round wall ring from alternating wedge bricks](image.png)

- **Need:** a thick circular wall or round tower drum with studs on top
- **How it works:** 3 x 2 wedge bricks stand side by side with their tapered sides together, each column turned 20 degrees, so 18 of them close a circle. Within a column left and right wedges alternate, shifted one stud sideways, and join by studs; neighbouring columns only touch.
- **Numbers:** 18 columns at 20 degrees; layers 24 LDU apart, up to 4 high; left and right wedges offset 20 LDU sideways; wedge origins about 89 LDU from the centre; about 13 studs across.
- **Key parts:** 6565 left 3 x 2 wedge brick in every other layer; 6564 right 3 x 2 wedge brick in the layers between
- **Mount:** Top studs and bottom sockets of every column are free; studs point up. The columns need a plate or base below, turned to each column's angle or loose, to hold them in the circle.
- **Adapt:** Add layers in the same left and right alternation for a taller drum; the 18 columns and 20 degree step must stay for this wedge.
- **Care:** Loose: the columns are not joined to each other and the ring holds only as far as something else ties them.

## Place it

```json
"assets": ["../../examples/techniques/0061-wedge-brick-ring/model.mpd"]

{"id": "wedge-brick-ring", "ref": "0061.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-50, 24, 10]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0061.ldr` | result | Eighteen-sided ring of wedge bricks, three to four layers high. | `"on": {"socket_at": [-50, 24, 10]}`; 3 undersides fit a host; keep X -124 to 121, Z -210 to 34 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0061](https://brick.camp/entry/wedge-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0061",
 "title": "Round wall ring from alternating wedge bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a thick circular wall or round tower drum with studs on top. 3 x 2 wedge bricks stand side by side with their tapered sides together, each column turned 20 degrees, so 18 of them close a circle. Within a column left and right wedges alternate, shifted one stud sideways, and join by studs; neighbouring columns only touch.",
 "aliases": ["technique:0061"],
 "families": ["technique", "rings"],
 "subjects": ["round tower wall", "circular wall with hole in middle", "chimney or well ring", "wedge bricks circle", "18 sided ring", "rocket or engine drum", "arena or colosseum base", "thick pipe section"],
 "techniques": ["polygon 18", "circle"],
 "key_parts": ["6564", "6565"],
 "section": "0061.ldr",
 "model": "examples/techniques/0061-wedge-brick-ring/model.mpd",
 "model_sha256": "4a839957350e3e50f8b4e5864bfab02889a86d4e4a20629d280626e5e8cbc88d",
 "parts_digest": "0bcea8dffd5551c2",
 "preview": "examples/techniques/0061-wedge-brick-ring/image.png",
 "source": "https://brick.camp/entry/wedge-ring/"
}]
```
