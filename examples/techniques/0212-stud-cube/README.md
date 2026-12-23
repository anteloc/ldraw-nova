# Exact 3 x 3 x 3 stud cube

![Exact 3 x 3 x 3 stud cube](image.png)

- **Need:** a true cube three studs wide, deep and tall
- **How it works:** Between a bottom and a top 3 x 3 plate, brackets turn plates and tiles on edge to form the upper front face and a back panel, while small plates and a brick fill the inside sideways. Layer thicknesses are mixed so the height comes out exactly equal to the width.
- **Numbers:** 60 x 60 x 60 LDU, excluding the top studs. Height equals 7.5 plates. 19 parts.
- **Key parts:** 11212 3 x 3 plate closing bottom and top; 41682 bracket giving sideways studs low inside; 36841 1 x 1 down bracket holding the front upright panel; 99781 1 x 2 down bracket holding the front upright panel; 63864 1 x 3 tile giving smooth faces; 3386 small half-round plate with a side stud inside
- **Mount:** Nine studs on top and the underside of the bottom plate are free, so it stacks like a brick.
- **Adapt:** Change the top colour for other block types. Keep the 60 LDU in every direction; a 1 x 3 tile or plate on edge makes a face layer 8 LDU thick.

## Place it

```json
"assets": ["../../examples/techniques/0212-stud-cube/model.mpd"]

{"id": "stud-cube", "ref": "0212.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, 0, 0]}}
```

Its colours: 6 Brown, 2 Green. Add `"recolour": {"6": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0212.ldr` | result | Brown cube with a green top plate. | `"on": {"socket_at": [0, 0, 0]}`; 9 undersides fit a host |

Source: [brick.camp 0212](https://brick.camp/entry/3x3x3-minecraft-cube/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0212",
 "title": "Exact 3 x 3 x 3 stud cube",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a true cube three studs wide, deep and tall. Between a bottom and a top 3 x 3 plate, brackets turn plates and tiles on edge to form the upper front face and a back panel, while small plates and a brick fill the inside sideways. Layer thicknesses are mixed so the height comes out exactly equal to the width.",
 "aliases": ["technique:0212"],
 "families": ["technique", "solids"],
 "subjects": ["Minecraft block", "grass block", "perfect cube", "pixel game voxel", "dirt block", "equal height and width", "small box cube"],
 "techniques": ["polyhedron 6"],
 "key_parts": ["11212", "3386", "36841", "41682", "63864", "99781"],
 "section": "0212.ldr",
 "model": "examples/techniques/0212-stud-cube/model.mpd",
 "model_sha256": "1f618c12d2b4c4469c95f3d290bfd73877b0d0e534dca9adb4387c3dba497737",
 "parts_digest": "f228512663db34fa",
 "preview": "examples/techniques/0212-stud-cube/image.png",
 "source": "https://brick.camp/entry/3x3x3-minecraft-cube/"
}]
```
