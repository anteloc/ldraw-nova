# Lowell sphere: six SNOT panels around a cube core

![Lowell sphere: six SNOT panels around a cube core](image.png)

- **Need:** a small solid-looking ball, globe or dome built from plates
- **How it works:** Eight 1x1 bricks with studs on four sides (4733) mark the corners of an 80 LDU cube core. Each of six identical curved panels presses the underside of its two 1x4 plates onto the core's corner studs, facing outward. The panel's stepped plate layers approximate the sphere.
- **Numbers:** Core 4x4x4 studs (80 LDU); panel 3 plates (24 LDU) thick; 128 LDU (16 plates) face to face, about 136 (6.8 studs) over studs; 6 panels of 11 parts plus 8 core bricks, 74 parts
- **Key parts:** 4733 corner bricks forming the core, side studs hold the panels; 3710 two per panel, the plates that lock onto core studs; 15573 four 1x2 jumper plates per panel filling the inner layer; 2420 four corner plates forming the middle step; 3022 2x2 plate, outermost cap of each panel
- **Mount:** Every face carries outward studs and no underside is free. Hang the ball by a face's four middle studs, or stand it on a plate: place core bricks and panels one by one, leave out the bottom panel and set the four lower core bricks upright, tops at Y 60. Their undersides then fit normal studs, 60 LDU apart. Two side panels reach 6 LDU below them, so put two 4 x 4 plates (3031) under the ball. Up is -Y; the core spans X -85 to -5, Y 0 to 80, Z -16 to 64.
- **Adapt:** Larger Lowell spheres use a bigger core and larger panels (see the linked Bram sphere generator for other sizes). Recolour panels for planets or balls.

## Place it

```json
"assets": ["../../examples/techniques/0108-lowell-sphere/model.mpd"]

{"id": "lowell-sphere", "ref": "0108.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-54.999, -24, 14.001]}}
```

Its colours: 4 Red, 25 Orange, 0 Black, 14 Yellow. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0108.ldr` | result | Six curved panels on the side studs of eight corner bricks; about 5 studs across. | `"under": {"stud_at": [-54.999, -24, 14.001]}`; 4 studs fit a host |
| `0108 - side.ldr` | segment | One curved face: two 1 x 4 plates, four jumpers, four corner plates and a 2 x 2 cap. | `"on": {"socket_at": [75, 16, 50]}`; 12 undersides fit a host; keep X -70 to 10, Z -60 to 40 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0108](https://brick.camp/entry/lowell-sphere/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0108",
 "title": "Lowell sphere: six SNOT panels around a cube core",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small solid-looking ball, globe or dome built from plates. Eight 1x1 bricks with studs on four sides (4733) mark the corners of an 80 LDU cube core. Each of six identical curved panels presses the underside of its two 1x4 plates onto the core's corner studs, facing outward. The panel's stepped plate layers approximate the sphere.",
 "aliases": ["technique:0108"],
 "families": ["technique", "solids"],
 "subjects": ["sphere", "ball on a roof or tower", "round dome", "observatory dome", "Lowell sphere", "SNOT globe", "planet", "studs on all sides", "cube core", "round head", "globe"],
 "techniques": ["polyhedron 6", "sphere"],
 "key_parts": ["15573", "2420", "3022", "3710", "4733"],
 "section": "0108.ldr",
 "model": "examples/techniques/0108-lowell-sphere/model.mpd",
 "model_sha256": "5b10455fa0909b36b9964e9a59c6194d3c052353b4fbafd4dc3e465a45f85877",
 "parts_digest": "415f95a764cbb23e",
 "preview": "examples/techniques/0108-lowell-sphere/image.png",
 "source": "https://brick.camp/entry/lowell-sphere/"
}]
```
