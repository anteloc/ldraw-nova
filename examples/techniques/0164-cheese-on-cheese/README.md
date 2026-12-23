# Facing cheese slopes make a thin two-colour strip

![Facing cheese slopes make a thin two-colour strip](image.png)

- **Need:** thin diagonal two-colour pattern or solid strip from paired cheese slopes
- **How it works:** Two 1x6 plates face each other stud side inward, each carrying four 1x1 cheese slopes. Each slope meets its opposite slope face to slope face, filling the 20 LDU gap. A 1x1 Technic brick at one end keeps that spacing, with the plate studs entering its hole from both sides.
- **Numbers:** Gap between the two plates 20 LDU (one stud width). Total thickness 36 LDU across the plates. Plates 120 LDU long; slope pairs repeat every 20 LDU; one half is turned 180 degrees.
- **Key parts:** 54200 1x1 cheese slope; two opposed ones make a square-section block split diagonally; 3666 1x6 plate on each side carrying one row of slopes; 6541 1x1 brick with hole that spaces the two plates one stud apart
- **Mount:** Plate undersides face outward on both sides. The holed brick has a stud on top and a socket below, pointing at right angles to the plate studs.
- **Adapt:** Lengthen with longer plates, adding one slope pair per stud. Keep the plates exactly 20 LDU apart and the two rows facing each other.

## Place it

```json
"assets": ["../../examples/techniques/0164-cheese-on-cheese/model.mpd"]

{"id": "cheese-on-cheese", "ref": "0164.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-55.176, 48, 17.318]}}
```

Its colours: 46 Trans_Yellow, 57 Trans_Orange, 14 Yellow, 25 Orange, 47 Trans_Clear, 38 Trans_Neon_Orange. Add `"recolour": {"46": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0164.ldr` | result | Two opposed rows of cheese slopes between two plates, spaced by a holed brick. | `"on": {"socket_at": [-55.176, 48, 17.318]}`; 1 underside fits a host |

Source: [brick.camp 0164](https://brick.camp/entry/cheese-on-cheese/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0164",
 "title": "Facing cheese slopes make a thin two-colour strip",
 "kind": "technique",
 "scope": "construction",
 "lesson": "thin diagonal two-colour pattern or solid strip from paired cheese slopes. Two 1x6 plates face each other stud side inward, each carrying four 1x1 cheese slopes. Each slope meets its opposite slope face to slope face, filling the 20 LDU gap. A 1x1 Technic brick at one end keeps that spacing, with the plate studs entering its hole from both sides.",
 "aliases": ["technique:0164"],
 "families": ["technique", "surfaces"],
 "subjects": ["cheese slope pattern both sides", "two colour diagonal stripes", "zigzag border trim", "wedge two slopes together", "sideways cheese slope mosaic", "thin decorative wall strip", "sawtooth band", "one stud thick spacing between plates"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3666", "54200", "6541"],
 "section": "0164.ldr",
 "model": "examples/techniques/0164-cheese-on-cheese/model.mpd",
 "model_sha256": "2f85c5fff434be41db669504ad718b8fe5595880fb3f24ccfec8669ae24068ec",
 "parts_digest": "93066a246a69b703",
 "preview": "examples/techniques/0164-cheese-on-cheese/image.png",
 "source": "https://brick.camp/entry/cheese-on-cheese/"
}]
```
