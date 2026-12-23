# Set exact odd angles with mirrored swivel hinge triangles

![Set exact odd angles with mirrored swivel hinge triangles](image.png)

- **Need:** I want a specific angle that stays exact, using swivel hinges
- **How it works:** Two right-angle plate corners are joined at their ends by two 1x4 swivel hinge plates, the second corner being the mirror image of the first across the line through the pivots. Only the two whole-stud legs between pivots matter, so the irrational hypotenuse needs no plate and the hinge angle is fixed by the leg ratio.
- **Numbers:** With pivot offsets of m and n studs, hinge angles are 2*atan(m/n) and 180 minus that. Modelled (offsets in LDU: angles): 40x20: 126.9/53.1; 60x20: 143.1/36.9; 100x20: 157.4/22.6; 60x40: 112.6/67.4; 100x40: 136.4/43.6; 100x60: 118.1/61.9.
- **Key parts:** 2429 swivel hinge plate 1x4, base half; 2430 swivel hinge plate 1x4, top half; 3623 1x3 plate as a leg; 3710 1x4 plate as a leg; 3666 1x6 plate as a leg; 2420 2x2 corner plate joining leg and hinge at a corner
- **Mount:** Flat in the x-z plane, studs up (-y). Fix one right-angle corner to the model on the stud grid; the mirrored corner then lies at the fixed angle with free studs and undersides.
- **Adapt:** Pick whole-stud legs m and n whose angle suits you and lengthen the plates to match. Use the supplementary angle at the other hinge.
- **Care:** In the 5 x 2 variant the second hinge is one plate higher than the 1x6 leg and no part bridges them; a corner plate seems to be needed, as in variant 3x2.

## Place it

```json
"assets": ["../../examples/techniques/0106-odd-hinge-angles/model.mpd"]

{"id": "odd-hinge-angles", "ref": "0106 - offset-2x1-angle-127.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-70, 8, -10]}}
```

Its colours: 14 Yellow. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0106 - offset-2x1-angle-127.ldr` | result | Pivots 2 studs by 1 apart; 126.9 and 53.1 degrees; 1x3 legs. | `"on": {"socket_at": [-70, 8, -10]}`; 3 undersides fit a host; keep X -30 to 46, Z -70 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0106 - offset-3x1-angle-143.ldr` | variant | Pivots 3 by 1; 143.1 and 36.9 degrees; 1x4 legs. | `"on": {"socket_at": [50, 8, -10]}`; 4 undersides fit a host; keep X -50 to 43, Z -75 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0106 - offset-5x1-angle-157.ldr` | variant | Pivots 5 by 1; 157.4 and 22.6 degrees; 1x6 legs. | `"on": {"socket_at": [170, 8, -10]}`; 6 undersides fit a host; keep X -50 to 78, Z -76 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0106 - offset-3x2-angle-113.ldr` | variant | Pivots 3 by 2; 112.6 and 67.4 degrees; 1x4 legs with 2x2 corner plates. | `"on": {"socket_at": [50, 8, 130]}`; 4 undersides fit a host; keep X -50 to 49, Z -92 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0106 - offset-5x2-angle-136.ldr` | variant | Pivots 5 by 2; 136.4 and 43.6 degrees; 1x6 legs. | `"on": {"socket_at": [170, 8, 130]}`; 6 undersides fit a host; keep X -50 to 84, Z -108 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0106 - offset-5x3-angle-118.ldr` | variant | Pivots 5 by 3; 118.1 and 61.9 degrees; 1x6 and 1x3 legs with corner plates. | `"on": {"socket_at": [170, 8, 290]}`; 9 undersides fit a host; keep X -50 to 88, Z -126 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0106](https://brick.camp/entry/hinge-swivel-hypotenuse-mirror/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0106",
 "title": "Set exact odd angles with mirrored swivel hinge triangles",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I want a specific angle that stays exact, using swivel hinges. Two right-angle plate corners are joined at their ends by two 1x4 swivel hinge plates, the second corner being the mirror image of the first across the line through the pivots. Only the two whole-stud legs between pivots matter, so the irrational hypotenuse needs no plate and the hinge angle is fixed by the leg ratio.",
 "aliases": ["technique:0106"],
 "families": ["technique", "angles"],
 "subjects": ["custom angle", "mirrored hypotenuse", "hypo technique", "swivel hinge angle table", "pythagorean", "angled wall exact", "53 degrees", "wall at an odd angle", "corner that is not 90 degrees", "bend a wall"],
 "techniques": ["stud turn"],
 "key_parts": ["2420", "2429", "2430", "3623", "3666", "3710"],
 "section": "0106 - offset-2x1-angle-127.ldr",
 "model": "examples/techniques/0106-odd-hinge-angles/model.mpd",
 "model_sha256": "d79f79af160a116053e92331a367674fea30e1c6059014ad2da7f3815ba9d0ac",
 "parts_digest": "35317e1c210d0222",
 "preview": "examples/techniques/0106-odd-hinge-angles/image.png",
 "source": "https://brick.camp/entry/hinge-swivel-hypotenuse-mirror/"
}]
```
