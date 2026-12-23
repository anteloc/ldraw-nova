# Lock swivel hinge angles by closing a triangle

![Lock swivel hinge angles by closing a triangle](image.png)

- **Need:** How do I hold a swivel hinge at a fixed angle?
- **How it works:** 1x4 swivel hinge plates sit at the corners, and each side's plate is stud-connected under the hinge halves of two corners. With three side lengths fixed between the pivots, the triangle's angles are fixed and the hinges cannot rotate.
- **Numbers:** Equilateral: sides 120 LDU (6 studs) pivot to pivot, interior 60 deg, hinge deflection 120 deg, 1x6 plates. Scalene: sides 8, 6 and 4 studs, angles about 29.0, 46.6 and 104.5 deg. Plate rows sit 10 LDU outside the pivot lines.
- **Key parts:** 2429 swivel hinge plate base half; 2430 swivel hinge plate top half; 3666 1x6 side plate; 3460 1x8 side of the scalene triangle; 3710 1x4 side of the scalene triangle
- **Mount:** Flat, studs up (-y). Fix one side to the model on its studs or underside; the other two sides then take their angles.
- **Adapt:** Choose any three whole-stud lengths that form a triangle and compute the angles with the law of cosines.
- **Care:** The scalene variant has no 2429 base halves in the model, so those corners are incomplete and need them in a real build.

## Place it

```json
"assets": ["../../examples/techniques/0107-hinge-triangle/model.mpd"]

{"id": "hinge-triangle", "ref": "0107 - equilateral-triangle.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [125, 8, 110]}}
```

Its colours: 14 Yellow, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0107 - single-swivel-demo.ldr` | variant | One hinge with two 1x6 plates at 120 degrees, showing it can rotate freely. | `"on": {"socket_at": [-40, 8, 110]}`; 6 undersides fit a host; keep X -50 to 88, Z -124 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0107 - equilateral-triangle.ldr` | result | Three hinges and three 1x6 plates forming a 6-stud equilateral triangle. | `"on": {"socket_at": [125, 8, 110]}`; 6 undersides fit a host; keep X -68 to 88, Z -124 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0107 - scalene-triangle-8-6-4.ldr` | variant | 1x8, 1x6 and 1x4 plates with only 2430 hinge halves at the corners. | `"on": {"socket_at": [132.536, 18, -105.774]}`; 2 undersides fit a host; keep X -105 to 18, Z -10 to 89 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0107](https://brick.camp/entry/hinge-swivel-triangle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0107",
 "title": "Lock swivel hinge angles by closing a triangle",
 "kind": "technique",
 "scope": "construction",
 "lesson": "How do I hold a swivel hinge at a fixed angle?. 1x4 swivel hinge plates sit at the corners, and each side's plate is stud-connected under the hinge halves of two corners. With three side lengths fixed between the pivots, the triangle's angles are fixed and the hinges cannot rotate.",
 "aliases": ["technique:0107"],
 "families": ["technique", "angles"],
 "subjects": ["triangle", "lock hinge angle", "swivel hinge brace", "triangulation", "60 degrees", "rigid angled frame", "custom triangle", "60 degree corner", "triangular floor", "stiff hinge"],
 "techniques": ["stud turn", "polygon 3"],
 "key_parts": ["2429", "2430", "3460", "3666", "3710"],
 "section": "0107 - equilateral-triangle.ldr",
 "model": "examples/techniques/0107-hinge-triangle/model.mpd",
 "model_sha256": "9d2173d0c34cf58908250dbc8077a14bd4e384dbefe7ca34c2b696eb90b32c0e",
 "parts_digest": "a364bcfa9dcf62b4",
 "preview": "examples/techniques/0107-hinge-triangle/image.png",
 "source": "https://brick.camp/entry/hinge-swivel-triangle/"
}]
```
