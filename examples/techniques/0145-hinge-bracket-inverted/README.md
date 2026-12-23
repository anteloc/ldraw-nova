# Compact bracket block with studs up and down

![Compact bracket block with studs up and down](image.png)

- **Need:** A 2 x 2 block with studs on both top and bottom
- **How it works:** An inverted bracket gives the downward studs, and a plate on its upright flange carries a hinge base lying on its side. The hinge top swings level to face up and takes a 2 x 2 plate, so top and bottom studs point opposite ways.
- **Numbers:** 180 degree stud reversal. Footprint 2 x 2 studs (40 x 40 LDU), 32 LDU (4 plates) between the top and bottom stud faces. 5 parts.
- **Key parts:** 99207 bracket with downward 2 x 2 studs and an upright 1 x 2 flange; 3023b spacer plate on the flange; 3937 hinge base mounted sideways; 3938 hinge top turned level, studs up; 3022 2 x 2 plate giving the top studs
- **Mount:** Four studs point up and four point down, aligned with each other; build on either face.
- **Adapt:** Change colours freely. For another size the bracket, spacer, hinge and top plate must all be matched; the 4 plate height comes from this stack.
- **Care:** The top plate is held by only the two studs of the hinge top.

## Place it

```json
"assets": ["../../examples/techniques/0145-hinge-bracket-inverted/model.mpd"]

{"id": "hinge-bracket-inverted", "ref": "0145 - bracket-hinge-block.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 6, 50], "socket_axis": "+Z"}}
```

Its colours: 7 Light_Grey, 14 Yellow, 4 Red, 0 Black, 25 Orange. Add `"recolour": {"7": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0145 - bracket-hinge-block.ldr` | result | Assembled 2 x 2 block with four studs up and four down. | `"on": {"socket_at": [-10, 6, 50], "socket_axis": "+Z"}`; 2 undersides fit a host; keep X -10 to 30, Z -14 to 18 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0145 - bracket-hinge-exploded.ldr` | exploded view | The same five parts pulled apart to show the build. | – |

Source: [brick.camp 0145](https://brick.camp/entry/hinge-topbase-in-bracket-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0145",
 "title": "Compact bracket block with studs up and down",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A 2 x 2 block with studs on both top and bottom. An inverted bracket gives the downward studs, and a plate on its upright flange carries a hinge base lying on its side. The hinge top swings level to face up and takes a 2 x 2 plate, so top and bottom studs point opposite ways.",
 "aliases": ["technique:0145"],
 "families": ["technique", "directions"],
 "subjects": ["studs on top and bottom", "reverse stud direction", "inverted building in 4 plates", "build downwards", "compact SNOT bracket block", "double sided 2x2", "upside down plates under a model"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3022", "3023b", "3937", "3938", "99207"],
 "section": "0145 - bracket-hinge-block.ldr",
 "model": "examples/techniques/0145-hinge-bracket-inverted/model.mpd",
 "model_sha256": "59bb76af5ae4255f70d5fbe8c317eb2e86e1d455798927a9e53e0a6cc1ba7074",
 "parts_digest": "9776aef9663fd558",
 "preview": "examples/techniques/0145-hinge-bracket-inverted/image.png",
 "source": "https://brick.camp/entry/hinge-topbase-in-bracket-snot/"
}]
```
