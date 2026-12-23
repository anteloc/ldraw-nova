# Plates lining an arch at 15 degree steps

![Plates lining an arch at 15 degree steps](image.png)

- **Need:** small plates following an arch curve at repeatable angles
- **How it works:** 1 x 1 plates are laid side by side against the curved underside of a 1 x 5 x 4 arch, studs pointing up into the curve. Each plate rests snugly on its neighbour, which turns it 15 degrees from the last; no stud or clip joint holds them.
- **Numbers:** Plate tilts from upright: 8, 23, 38 and 53 degrees (15 degrees apart). Plate centres about 22 LDU apart. Arch is 1 x 5 studs, 4 bricks high.
- **Key parts:** 2339 1 x 5 x 4 arch whose curve sets the angles; 3024 1 x 1 plates that line the curve
- **Mount:** The arch keeps its top studs and leg underside for building; the plates' undersides face down along the curve.
- **Adapt:** Use more or fewer plates along the curve; keep them touching so each step stays 15 degrees. A linked source suggests a similar idea for rounded wing or fin edges.
- **Care:** The plates have no joint in the model; in a real build they need another way to stay in place.

## Place it

```json
"assets": ["../../examples/techniques/0050-arch-lining-plates/model.mpd"]

{"id": "arch-lining-plates", "ref": "0050.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-40.508, 79, -39.492]}}
```

Its colours: 14 Yellow, 25 Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0050.ldr` | result | Arch with four 1 x 1 plates fanned along its underside. | `"on": {"socket_at": [-40.508, 79, -39.492]}`; 1 underside fits a host; keep X -10 to 90, Z -10 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0050](https://brick.camp/entry/arch-with-inner-plates/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0050",
 "title": "Plates lining an arch at 15 degree steps",
 "kind": "technique",
 "scope": "construction",
 "lesson": "small plates following an arch curve at repeatable angles. 1 x 1 plates are laid side by side against the curved underside of a 1 x 5 x 4 arch, studs pointing up into the curve. Each plate rests snugly on its neighbour, which turns it 15 degrees from the last; no stud or clip joint holds them.",
 "aliases": ["technique:0050"],
 "families": ["technique", "angles"],
 "subjects": ["curved underside of an arch", "15 degree angle", "lining inside an arch", "rounded wing edge", "smooth curve from small plates", "fan of tilted plates", "vault or tunnel curve detail", "stone voussoirs in an archway"],
 "techniques": ["stud tilt 8", "stud tilt 15", "stud tilt 30", "stud tilt 38", "stud tilt 45"],
 "key_parts": ["2339", "3024"],
 "section": "0050.ldr",
 "model": "examples/techniques/0050-arch-lining-plates/model.mpd",
 "model_sha256": "0928ef0c53fe3beebf60bda54b57b57dbbabd987ba74a88a7c57a28137ca0f52",
 "parts_digest": "0650cc9c2c28f0ef",
 "preview": "examples/techniques/0050-arch-lining-plates/image.png",
 "source": "https://brick.camp/entry/arch-with-inner-plates/"
}]
```
