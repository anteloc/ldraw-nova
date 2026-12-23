# Curved brick puts two studs on the half-stud

![Curved brick puts two studs on the half-stud](image.png)

- **Need:** Shift parts half a stud sideways on top of a 2 x 2 brick
- **How it works:** The 2 x 2 curved-top brick sits on a normal stud grid underneath but carries only two studs, in a row along its centre line. Whatever goes on them is offset half a stud from the grid below, between two rounded shoulders.
- **Numbers:** Offset 10 LDU sideways. Footprint 2 x 2 studs (40 x 40 LDU), 24 LDU from its underside to the stud base on top. Two top studs 20 LDU apart.
- **Key parts:** 30165 curved brick with two centred studs; 3020 clear 2 x 4 plate showing the normal grid underneath; 3710 clear 1 x 4 plate showing the centred row on top
- **Mount:** Sits on any 2 x 2 patch of studs, studs up. The two centred top studs take a plate one stud wide or more.
- **Adapt:** Repeat along the ridge for a longer rounded spine. The half-stud offset is across the ridge only; along it the studs stay on grid.
- **Care:** The sides are rounded, so only the two centre studs can carry parts.

## Place it

```json
"assets": ["../../examples/techniques/0140-curved-top-half-offset/model.mpd"]

{"id": "curved-top-half-offset", "ref": "0140.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [10, 40, 45]}}
```

Its colours: 47 Trans_Clear, 25 Orange. Add `"recolour": {"47": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0140.ldr` | result | Curved 2 x 2 brick on a 2 x 4 plate carrying a centred 1 x 4 plate. | `"on": {"socket_at": [10, 40, 45]}`; 8 undersides fit a host |

Source: [brick.camp 0140](https://brick.camp/entry/brick-2x2-curved-top-with-2-studs/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0140",
 "title": "Curved brick puts two studs on the half-stud",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Shift parts half a stud sideways on top of a 2 x 2 brick. The 2 x 2 curved-top brick sits on a normal stud grid underneath but carries only two studs, in a row along its centre line. Whatever goes on them is offset half a stud from the grid below, between two rounded shoulders.",
 "aliases": ["technique:0140"],
 "families": ["technique", "offsets"],
 "subjects": ["half stud offset", "jumper with rounded sides", "curved hull top", "rounded roof ridge", "centre a 1 wide plate on 2 wide base", "domed engine cover", "rounded vehicle hood with studs"],
 "techniques": ["stud shift 10"],
 "key_parts": ["30165", "3020", "3710"],
 "section": "0140.ldr",
 "model": "examples/techniques/0140-curved-top-half-offset/model.mpd",
 "model_sha256": "f31dedc1723ebcf0974f002fe751926d792053ac08fbede47a53d1bf9ac360de",
 "parts_digest": "6d8d76ba929ed80c",
 "preview": "examples/techniques/0140-curved-top-half-offset/image.png",
 "source": "https://brick.camp/entry/brick-2x2-curved-top-with-2-studs/"
}]
```
