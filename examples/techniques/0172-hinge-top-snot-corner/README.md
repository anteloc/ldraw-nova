# Hinge tops give studs up and forward

![Hinge tops give studs up and forward](image.png)

- **Need:** Studs facing up and forward at a right angle in a tiny space
- **How it works:** Two 1x2 hinge bases, one brick apart in height and one stud apart in depth, each carry a 2x2 hinge top. The upper top lies flat with studs up and the lower one swings up 90 degrees with studs forward. An upside-down 1x2x1 panel sits in the corner between them.
- **Numbers:** 90 degrees between the two stud faces. Block 2 studs wide, 2 studs deep, 2 bricks high (40 x 40 x 48 LDU). Four studs up and four studs forward, 20 LDU pitch.
- **Key parts:** 6134 2x2 hinge top; one gives the top stud face, one the front stud face; 3937 1x2 hinge base carrying each top; 4865a 1x2x1 panel, upside down, fills the corner between the two tops; 3004 1x2 brick that raises the rear hinge base
- **Mount:** The lower hinge base and the brick under the upper base plug onto a 2x2 stud area. Four studs face up and four face forward, ready for plates or tiles.
- **Adapt:** Repeat side by side every 2 studs for a wider sideways stud face. Keep the one brick height and one stud depth offsets between the two hinge bases.
- **Care:** The panel has no stud connection; it is only enclosed by the hinge tops.

## Place it

```json
"assets": ["../../examples/techniques/0172-hinge-top-snot-corner/model.mpd"]

{"id": "hinge-top-snot-corner", "ref": "0172.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 72, 45]}}
```

Its colours: 47 Trans_Clear, 14 Yellow, 25 Orange, 4 Red, 7 Light_Grey. Add `"recolour": {"47": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0172.ldr` | result | Hinge corner with four studs up and four forward, shown with clear surrounding bricks and base. | `"on": {"socket_at": [-10, 72, 45]}`; 8 undersides fit a host |

Source: [brick.camp 0172](https://brick.camp/entry/hinge-2x2-tops-on-panel-1x2x1/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0172",
 "title": "Hinge tops give studs up and forward",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Studs facing up and forward at a right angle in a tiny space. Two 1x2 hinge bases, one brick apart in height and one stud apart in depth, each carry a 2x2 hinge top. The upper top lies flat with studs up and the lower one swings up 90 degrees with studs forward. An upside-down 1x2x1 panel sits in the corner between them.",
 "aliases": ["technique:0172"],
 "families": ["technique", "directions"],
 "subjects": ["studs forward and up", "sideways building corner", "snot without brackets", "front facing studs", "cube corner two directions", "hinge snot trick", "vertical plate face", "car grille mount"],
 "techniques": ["stud tilt 90"],
 "key_parts": ["3004", "3937", "4865a", "6134"],
 "section": "0172.ldr",
 "model": "examples/techniques/0172-hinge-top-snot-corner/model.mpd",
 "model_sha256": "a627875883865377d694c145e83fcc49e8c785996c9e4bf01ffc3228a8870964",
 "parts_digest": "f179b82a3c23f582",
 "preview": "examples/techniques/0172-hinge-top-snot-corner/image.png",
 "source": "https://brick.camp/entry/hinge-2x2-tops-on-panel-1x2x1/"
}]
```
