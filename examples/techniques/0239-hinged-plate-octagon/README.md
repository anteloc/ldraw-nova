# Regular octagon with 5-stud sides and spokes

![Regular octagon with 5-stud sides and spokes](image.png)

- **Need:** A flat eight-sided ring about 14 studs across
- **How it works:** Eight spokes clip onto an octagonal bar frame at the centre and reach out to 1 x 5 rim plates. Hinge plates at the corners, under the rim, set the 45 degree turns, with offset plates tying the four straight sides to the base.
- **Numbers:** 8 sides, 45 degree steps; rim stud centres 129.4 LDU from the middle; about 279 LDU (14 studs) across flats; rim plates 5 studs long; corner misfit about 0.5 LDU.
- **Key parts:** 30033 Central octagonal bar frame that the spokes clip onto; 63868 Clip plate at the inner end of each spoke; 78329 1 x 5 plates for the spokes and the rim; 2429 Hinge base half at a corner; 2430 Hinge top half at a corner; 34103 Offset plates that seat the straight sides on the base
- **Mount:** Rim and spoke tops give studs facing up. The four straight sides sit on offset plates on the stud grid; the diagonal sides hang from the hinges. The central frame has top studs.
- **Adapt:** Keep the 1 x 5 sides with hinges at the corners. Add layers of rim plates on top for a wall.
- **Care:** The corners and diagonals are slightly off the grid: a near fit, not exact geometry.

## Place it

```json
"assets": ["../../examples/techniques/0239-hinged-plate-octagon/model.mpd"]

{"id": "hinged-plate-octagon", "ref": "0239 - spoked-octagon.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [9.992, -8, -129.445]}}
```

Its colours: 2 Green, 14 Yellow, 8 Dark_Grey, 15 White, 25 Orange, 0 Black. Add `"recolour": {"2": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0239 - spoked-octagon.ldr` | result | Eight-sided rim with hinged corners and eight spokes to a central hub. | `"on": {"socket_at": [9.992, -8, -129.445]}`; 24 undersides fit a host |
| `0239 - base-plates.ldr` | aid | Four 8 x 8 plates forming a 16 x 16 display base. | – |

Source: [brick.camp 0239](https://brick.camp/entry/1x5-plate-octagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0239",
 "title": "Regular octagon with 5-stud sides and spokes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A flat eight-sided ring about 14 studs across. Eight spokes clip onto an octagonal bar frame at the centre and reach out to 1 x 5 rim plates. Hinge plates at the corners, under the rim, set the 45 degree turns, with offset plates tying the four straight sides to the base.",
 "aliases": ["technique:0239"],
 "families": ["technique", "rings"],
 "subjects": ["octagon ring", "8 sided floor or platform", "round tower base", "fountain or well outline", "large wheel with spokes", "gazebo roof frame", "octagonal window frame"],
 "techniques": ["stud turn 45", "polygon 8"],
 "key_parts": ["2429", "2430", "30033", "34103", "63868", "78329"],
 "section": "0239 - spoked-octagon.ldr",
 "model": "examples/techniques/0239-hinged-plate-octagon/model.mpd",
 "model_sha256": "d51a88892f3885eebae6e1e9b1178ee4f626907a89e6cfb49eaef6c3ab2e6181",
 "parts_digest": "08b06f015147ab6a",
 "preview": "examples/techniques/0239-hinged-plate-octagon/image.png",
 "source": "https://brick.camp/entry/1x5-plate-octagon/"
}]
```
