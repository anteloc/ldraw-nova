# A 3-4-5 triangle with its inscribed circle

![A 3-4-5 triangle with its inscribed circle](image.png)

- **Need:** a right triangle frame with exact 37 and 53 degree corners
- **How it works:** Wedge plates and a corner plate fill a right triangle in the lower layer, and straight 1 x 3, 1 x 4 and 1 x 5 plates on top edge its three sides, the longest one turned to match the slant. A round 2 x 2 tile sits one stud from each side as the inscribed circle.
- **Numbers:** Inner triangle 60 x 80 x 100 LDU (3-4-5 studs); corners 90, 36.87 and 53.13 degrees; circle radius 20 LDU; 2 plates high.
- **Key parts:** 78329 1 x 5 plate as the slanted long side; 3710 1 x 4 plate as a leg; 3623 1 x 3 plate as the other leg; 43723a left wedge plate filling the slant; 43722a right wedge plate filling a leg side; 24307 small right wedge; 24299 small left wedge; 2420 corner plate at the right angle, carrying the circle; 4150 clear round tile showing the inscribed circle
- **Mount:** The three edge plates give free studs on top; the wedge plates underneath offer their undersides.
- **Adapt:** Scale up in the 3-4-5 ratio. Other straight plate lengths keep the same slant only if the legs stay in the ratio 3 to 4.
- **Care:** The slanted half and the right-angle half only touch; no stud joins them, so add a plate across both. The clear tile is mostly there to show the circle.

## Place it

```json
"assets": ["../../examples/techniques/0257-triangle-inscribed-circle/model.mpd"]

{"id": "triangle-inscribed-circle", "ref": "0257.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [10, 8, -30]}}
```

Its colours: 7 Light_Grey, 4 Red, 25 Orange, 320 Dark_Red, 14 Yellow, 19 Tan, 47 Trans_Clear. Add `"recolour": {"7": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0257.ldr` | result | Right triangle of wedge plates edged by three straight plates with a round tile inside. | `"on": {"socket_at": [10, 8, -30]}`; 9 undersides fit a host; keep X -30 to 82, Z -66 to 30 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0257](https://brick.camp/entry/wedged-triangle-with-inscribed-circle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0257",
 "title": "A 3-4-5 triangle with its inscribed circle",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a right triangle frame with exact 37 and 53 degree corners. Wedge plates and a corner plate fill a right triangle in the lower layer, and straight 1 x 3, 1 x 4 and 1 x 5 plates on top edge its three sides, the longest one turned to match the slant. A round 2 x 2 tile sits one stud from each side as the inscribed circle.",
 "aliases": ["technique:0257"],
 "families": ["technique", "angles"],
 "subjects": ["3-4-5 triangle", "37 degree wall", "angled roof outline", "triangular floor", "pythagorean angle", "diagonal wall with wedge plates", "circle inside triangle", "arrowhead"],
 "techniques": ["stud turn 37", "polygon 3"],
 "key_parts": ["2420", "24299", "24307", "3623", "3710", "4150", "43722a", "43723a", "78329"],
 "section": "0257.ldr",
 "model": "examples/techniques/0257-triangle-inscribed-circle/model.mpd",
 "model_sha256": "31bd2fa60c1f7fa6351c0c85433c5de9cc593394643223b0cfb8ea71301238ec",
 "parts_digest": "f01125d7b6f14ae1",
 "preview": "examples/techniques/0257-triangle-inscribed-circle/image.png",
 "source": "https://brick.camp/entry/wedged-triangle-with-inscribed-circle/"
}]
```
