# Octagonal column from plates on side-stud bricks

![Octagonal column from plates on side-stud bricks](image.png)

- **Need:** A small eight-sided column, barrel or tower with studded faces
- **How it works:** Two 1x1 bricks with studs on four sides are stacked with two plates between them, the upper one turned 45 degrees, giving studs in eight directions. Plates stacked sideways on those studs reach out equally, and 1x4 plates on the outside form the eight faces, each held by two studs.
- **Numbers:** 8 faces at 45 degrees; face 34 LDU from the axis, 68 LDU across flats (76 over studs); 80 LDU tall; face plates 20 wide and 80 long, leaving gaps of about 8 LDU at the corners.
- **Key parts:** 4733 core brick with studs on four sides; two, turned 45 degrees to each other; 3024 plates spacing the two core bricks; 3023b two sideways spacer plates on each core stud; 3710 1x4 plate forming each outer face
- **Mount:** Axis vertical: the bottom plate's underside and the top core brick's stud are free for stacking, and every outer face offers 4 sideways studs.
- **Adapt:** A taller column needs longer face plates and more core layers, alternating straight and turned 45 degrees; keep the face radius equal on all eight sides. Tile the faces for a smooth barrel.
- **Care:** Face corners do not meet, leaving small gaps. The turned upper core sits on a single central stud.

## Place it

```json
"assets": ["../../examples/techniques/0244-octagon-plate-column/model.mpd"]

{"id": "octagon-plate-column", "ref": "0244 - octagon-column.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, 0, 0]}}
```

Its colours: 14 Yellow, 25 Orange, 19 Tan, 71 Light_Bluish_Grey, 72 Dark_Bluish_Grey, 0 Black. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0244 - octagon-column.ldr` | result | Finished eight-sided column with studded 1x4 faces. | `"on": {"socket_at": [0, 0, 0]}`; 1 underside fits a host; keep X -34 to 34, Z -34 to 34 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0244 - octagon-core-exploded.ldr` | exploded view | The core and spacer plates pulled apart to show the two turned layers. | – |

Source: [brick.camp 0244](https://brick.camp/entry/plate-octagon-cylinder/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0244",
 "title": "Octagonal column from plates on side-stud bricks",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A small eight-sided column, barrel or tower with studded faces. Two 1x1 bricks with studs on four sides are stacked with two plates between them, the upper one turned 45 degrees, giving studs in eight directions. Plates stacked sideways on those studs reach out equally, and 1x4 plates on the outside form the eight faces, each held by two studs.",
 "aliases": ["technique:0244"],
 "families": ["technique", "rings"],
 "subjects": ["octagonal column", "eight sided cylinder", "small round tower", "barrel", "pillar with studs all around", "45 degree faces", "rocket body core", "lamp post base"],
 "techniques": ["stud tilt 45", "stud tilt 90", "stud tilt 135", "stud tilt 180", "polygon 8"],
 "key_parts": ["3023b", "3024", "3710", "4733"],
 "section": "0244 - octagon-column.ldr",
 "model": "examples/techniques/0244-octagon-plate-column/model.mpd",
 "model_sha256": "a5e3e0a178715d93dd342091429abe82ab874018337f83536fc4d5c183be4b5a",
 "parts_digest": "8f0fcd8dbc3e68bb",
 "preview": "examples/techniques/0244-octagon-plate-column/image.png",
 "source": "https://brick.camp/entry/plate-octagon-cylinder/"
}]
```
