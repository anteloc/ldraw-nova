# Clip light plate as a double-sided connector

![Clip light plate as a double-sided connector](image.png)

- **Need:** attach plates above and below while showing a sideways stud
- **How it works:** The 1x1 plate with clip light holder stands on its side. Its holder ring reaches one stud forward, one plate thick, and sits between two 1x1 plates, one upright and one upside down, entering both undersides.
- **Numbers:** Studs at 90 and 180 degrees. Ring gap 8 LDU between the two 1x1 plates, centred one stud forward of the side plate. The pair of plates spans 24 LDU (one brick) from face to face.
- **Key parts:** 4081b 1x1 plate with clip light holder; the ring connects to both neighbours; 3024 1x1 plates above and below the ring
- **Mount:** The clip light plate's stud faces sideways and its underside is free on the other side; the two 1x1 plates offer a stud up and a stud down.
- **Adapt:** Replace the 1x1 plates with larger plates to carry structures up and down from one sideways plate.
- **Care:** Use the thick 4081b holder; the older 4081a holder is only 4 LDU wide and does not fill the 8 LDU gap.

## Place it

```json
"assets": ["../../examples/techniques/0183-clip-light-connector/model.mpd"]

{"id": "clip-light-connector", "ref": "0183.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-12, 2, -40]}}
```

Its colours: 47 Trans_Clear, 4 Red. Add `"recolour": {"47": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0183.ldr` | result | Sideways clip light plate holding one 1x1 plate above and one inverted below its ring. | `"under": {"stud_at": [-12, 2, -40]}`; 1 stud fits a host |

Source: [brick.camp 0183](https://brick.camp/entry/plate-1x1-with-clip-light/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0183",
 "title": "Clip light plate as a double-sided connector",
 "kind": "technique",
 "scope": "construction",
 "lesson": "attach plates above and below while showing a sideways stud. The 1x1 plate with clip light holder stands on its side. Its holder ring reaches one stud forward, one plate thick, and sits between two 1x1 plates, one upright and one upside down, entering both undersides.",
 "aliases": ["technique:0183"],
 "families": ["technique", "directions"],
 "subjects": ["studs up down and sideways", "plate with light holder trick", "invert building direction", "one stud SNOT connector", "hold a plate upside down", "three direction stud node"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["3024", "4081b"],
 "section": "0183.ldr",
 "model": "examples/techniques/0183-clip-light-connector/model.mpd",
 "model_sha256": "29929a09d9b25586530e48da0019f8950bab49205308fd63a39bc0e31d6b6fbc",
 "parts_digest": "192164ad964e0bb8",
 "preview": "examples/techniques/0183-clip-light-connector/image.png",
 "source": "https://brick.camp/entry/plate-1x1-with-clip-light/"
}]
```
