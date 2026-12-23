# Studs on two opposite walls inside a panel frame

![Studs on two opposite walls inside a panel frame](image.png)

- **Need:** a narrow block with side detail on both front and back
- **How it works:** Two 1 x 2 x 3 panels back to back make an I-shaped spine. Three sideways layers of 1 x 4 plates and 1 x 1 bricks wrap its web between the flanges, the middle layer turned opposite to the other two.
- **Numbers:** About 80 wide x 40 deep x 72 tall LDU (4 studs, 2 studs, 3 bricks); three layers 20 LDU each, 60 LDU together; studs turned 90 degrees to face front or back.
- **Key parts:** 2362b spine whose top and bottom flanges hold the layers; 3710 front and back face of each layer; 3005 side posts linking the two face plates; 3023b lines the panel web with the tile on the other side; 3069b lines the panel web opposite the small plate
- **Mount:** Panel studs on top and panel bottom join the stack above and below, studs up. Front and back show studs or undersides, row by row.
- **Adapt:** Choose each layer's facing independently to put studs on the front or back. Keep the layer height of one stud (20 LDU).
- **Care:** The sideways layers are not joined to each other or clutched to the panels; the panel flanges enclose them.

## Place it

```json
"assets": ["../../examples/techniques/0089-panel-framed-stud-layers/model.mpd"]

{"id": "panel-framed-stud-layers", "ref": "0089 - panel-framed-stud-layers.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [70, 50, 88]}}
```

Its colours: 25 Orange, 14 Yellow, 71 Light_Bluish_Grey. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0089 - panel-frame-exploded.ldr` | exploded view | The panel spine and one layer of the frame pulled apart. | – |
| `0089 - panel-framed-stud-layers.ldr` | result | Spine with three sideways layers showing studs and undersides on both faces. | `"on": {"socket_at": [70, 50, 88]}`; 4 undersides fit a host |

Source: [brick.camp 0089](https://brick.camp/entry/panels-in-plate-frame/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0089",
 "title": "Studs on two opposite walls inside a panel frame",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a narrow block with side detail on both front and back. Two 1 x 2 x 3 panels back to back make an I-shaped spine. Three sideways layers of 1 x 4 plates and 1 x 1 bricks wrap its web between the flanges, the middle layer turned opposite to the other two.",
 "aliases": ["technique:0089"],
 "families": ["technique", "directions"],
 "subjects": ["sideways studs on both sides of a wall", "cockpit control panel detail", "thin block with front and back detail", "SNOT inside a frame", "grille or louvre face", "machine console box", "rotate plates within a wall"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["2362b", "3005", "3023b", "3069b", "3710"],
 "section": "0089 - panel-framed-stud-layers.ldr",
 "model": "examples/techniques/0089-panel-framed-stud-layers/model.mpd",
 "model_sha256": "21548ee204801bc2bda7e29953266755d808f9d1f5c9481890722cad6cb75361",
 "parts_digest": "4a6e5488eb3e9c77",
 "preview": "examples/techniques/0089-panel-framed-stud-layers/image.png",
 "source": "https://brick.camp/entry/panels-in-plate-frame/"
}]
```
