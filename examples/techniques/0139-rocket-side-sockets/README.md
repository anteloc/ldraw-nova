# Thruster brick takes studs on three sides

![Thruster brick takes studs on three sides](image.png)

- **Need:** Attach small parts sideways on both sides and one end of a brick
- **How it works:** The positioning-rocket brick has three flared nozzles, two on opposite sides and one on an end. Each nozzle mouth takes a stud, so a plate pushed in stands vertically with its underside facing outward.
- **Numbers:** Studs on top point up. Nozzle mouths face three horizontal directions 90 degrees apart; the two side mouths are 60 LDU apart (30 each side of the centre line). Nozzle axes lie 10 LDU below the brick top. Overall about 3 x 3 studs, one brick high.
- **Key parts:** 3963 brick whose three nozzles take studs sideways; 3024 clear 1 x 1 plates showing where a stud plugs into each nozzle
- **Mount:** The brick mounts like a normal brick, studs up. The three nozzles take a part with a stud, whose stud then points inward.
- **Adapt:** Plug a part with a single free stud into a nozzle: lamps, fins, plate details. The 30 LDU mouth distance and the height 10 LDU below the top are fixed by the part.

## Place it

```json
"assets": ["../../examples/techniques/0139-rocket-side-sockets/model.mpd"]

{"id": "rocket-side-sockets", "ref": "0139.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, -80, 24]}}
```

Its colours: 47 Trans_Clear, 14 Yellow. Add `"recolour": {"47": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0139.ldr` | result | Rocket brick with a clear plate plugged into each of its three nozzles. | `"on": {"socket_at": [0, -80, 24]}`; 1 underside fits a host; keep X -30 to 30, Z -30 to 30 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0139](https://brick.camp/entry/brick-2x1-with-positioning-rockets/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0139",
 "title": "Thruster brick takes studs on three sides",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Attach small parts sideways on both sides and one end of a brick. The positioning-rocket brick has three flared nozzles, two on opposite sides and one on an end. Each nozzle mouth takes a stud, so a plate pushed in stands vertically with its underside facing outward.",
 "aliases": ["technique:0139"],
 "families": ["technique", "directions"],
 "subjects": ["thrusters on a spaceship", "sideways connection on three sides", "attach parts to the side of a brick", "engine nozzles", "brick with rockets", "side facing lamps at 90 degrees", "spacecraft greebling"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["3024", "3963"],
 "section": "0139.ldr",
 "model": "examples/techniques/0139-rocket-side-sockets/model.mpd",
 "model_sha256": "4e23547b00c0ea7323bda103e1bc9eac4e7cc75c35287675f6ad9475f53ac1d6",
 "parts_digest": "bfa47b4c2a8e766b",
 "preview": "examples/techniques/0139-rocket-side-sockets/image.png",
 "source": "https://brick.camp/entry/brick-2x1-with-positioning-rockets/"
}]
```
