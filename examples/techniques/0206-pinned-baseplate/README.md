# Pin a plate base to a thinner baseplate

![Pin a plate base to a thinner baseplate](image.png)

- **Need:** Join a plate-thick base to a baseplate edge at same ground level
- **How it works:** A 1x2 brick with pin sits on the baseplate at its edge, with the pin pointing across the seam. A 1x2 pin connector plate sits on the neighbouring plate and takes the pin in its lower hole. This ties the two bases together even though their stud tops differ in height.
- **Numbers:** Baseplate 4 LDU thick, plate 8 LDU, both bottoms level, so a 4 LDU stud-height difference. Seam at Z = 0; brick centre 10 LDU one side, connector 10 LDU the other. Joint about 2 x 2 studs x 2 bricks. 2 joining parts.
- **Key parts:** 2458 1x2 brick with pin, on the baseplate side; 32530 1x2 pin connector plate, on the plate side, receives the pin
- **Mount:** Press 2458 onto two studs along the baseplate edge and 32530 onto two studs along the adjoining plate edge, pin facing the connector. Up is -Y. The connector's upper hole stays free for another pin or axle.
- **Adapt:** Repeat the pair along the seam for more joints. Use the free upper hole to add further Technic connections.

## Place it

```json
"assets": ["../../examples/techniques/0206-pinned-baseplate/model.mpd"]

{"id": "pinned-baseplate", "ref": "0206.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-115, 0, 70]}}
```

Its colours: 2 Green, 19 Tan, 4 Red, 72 Dark_Bluish_Grey. Add `"recolour": {"2": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0206.ldr` | result | Brick with pin on a baseplate, plugged into the pin connector plate on a plate base; both bases end up level. | `"on": {"socket_at": [-115, 0, 70]}`; 128 undersides fit a host; keep X -150 to 170, Z -230 to 90 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0206](https://brick.camp/entry/technic-plate-pin-connector-pinned-to-brick) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0206",
 "title": "Pin a plate base to a thinner baseplate",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Join a plate-thick base to a baseplate edge at same ground level. A 1x2 brick with pin sits on the baseplate at its edge, with the pin pointing across the seam. A 1x2 pin connector plate sits on the neighbouring plate and takes the pin in its lower hole. This ties the two bases together even though their stud tops differ in height.",
 "aliases": ["technique:0206"],
 "families": ["technique", "offsets"],
 "subjects": ["connect baseplates", "plate to baseplate", "modular joint", "pin connection", "brick with pin", "join bases", "4 LDU height difference", "join a baseplate to plates", "baseplate height", "modular building pins"],
 "techniques": ["stud lift 4"],
 "key_parts": ["2458", "32530"],
 "section": "0206.ldr",
 "model": "examples/techniques/0206-pinned-baseplate/model.mpd",
 "model_sha256": "77b3ec59dced2bc3c1f3d27ffcb95d758372aac575cc2dcf32eeb88e03d1a39d",
 "parts_digest": "4473beb6a62e3b9c",
 "preview": "examples/techniques/0206-pinned-baseplate/image.png",
 "source": "https://brick.camp/entry/technic-plate-pin-connector-pinned-to-brick"
}]
```
