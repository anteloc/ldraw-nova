# Make side studs with half pins in Technic bricks

![Make side studs with half pins in Technic bricks](image.png)

- **Need:** I need a stud on the side of a brick
- **How it works:** The pin end of a half pin (4274) pushes into the hole of a Technic brick. Its short stud end stays outside the side face, so the brick gets a sideways stud.
- **Numbers:** Studs tilted 90 deg. Side stud axis is 10 LDU below the brick top. 1x1 brick: one stud at its centre. 1x2: two side studs 20 LDU apart, under the top studs. 1x4: side studs 20 LDU each side of centre, between the top studs.
- **Key parts:** 4274 half pin; its stud end is the sideways stud; 6541 1x1 Technic brick with one hole; 32000 1x2 Technic brick with two holes; 3701 1x4 Technic brick with three holes
- **Mount:** The brick keeps its top studs and underside, so it stacks normally with -Y up. The half pin studs face -Z and take plates or tiles sideways.
- **Adapt:** Use any Technic brick with holes; fill only the holes where a side stud is needed. Holes in the 1x2 lie under the studs, in the 1x4 between them.

## Place it

```json
"assets": ["../../examples/techniques/0001-half-pin-side-studs/model.mpd"]

{"id": "half-pin-side-studs", "ref": "0001 - side-stud-1x1.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-50, 0, -50]}}
```

Its colours: 71 Light_Bluish_Grey, 14 Yellow. Add `"recolour": {"71": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0001 - side-stud-1x1.ldr` | result | 1x1 Technic brick with one half pin as side stud. | `"on": {"socket_at": [-50, 0, -50]}`; 1 underside fits a host |
| `0001 - side-studs-1x2.ldr` | variant | 1x2 Technic brick with two half-pin side studs. | `"on": {"socket_at": [-30, 0, -10]}`; 2 undersides fit a host |
| `0001 - side-studs-1x4.ldr` | variant | 1x4 Technic brick with half pins in the two outer holes. | `"on": {"socket_at": [30, 0, 30]}`; 4 undersides fit a host |
| `6541.dat` | aid | Empty 1x1 Technic brick, showing the hole. | a part: `part 6541` lists its studs and undersides |
| `4274.dat` | aid | A half pin on its own, showing both ends. | a part: `part 4274` lists its studs and undersides |

Source: [brick.camp 0001](https://brick.camp/entry/technic-brick-with-halfpins/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0001",
 "title": "Make side studs with half pins in Technic bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I need a stud on the side of a brick. The pin end of a half pin (4274) pushes into the hole of a Technic brick. Its short stud end stays outside the side face, so the brick gets a sideways stud.",
 "aliases": ["technique:0001"],
 "families": ["technique", "directions"],
 "subjects": ["stud on the side of a brick", "sideways stud", "SNOT with Technic brick", "headlight brick substitute", "attach plate to wall face", "side mounted detail", "build sideways 90 degrees", "Technic pin as stud"],
 "techniques": ["stud tilt 90"],
 "key_parts": ["32000", "3701", "4274", "6541"],
 "section": "0001 - side-stud-1x1.ldr",
 "model": "examples/techniques/0001-half-pin-side-studs/model.mpd",
 "model_sha256": "2531e2a47d5c4aa40dec00def9d630cea7e9439c37e38abc4a93608d7de10219",
 "parts_digest": "83829265ff36c4cf",
 "preview": "examples/techniques/0001-half-pin-side-studs/image.png",
 "source": "https://brick.camp/entry/technic-brick-with-halfpins/"
}]
```
