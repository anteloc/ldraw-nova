# Flat gear held on tubes between two facing plates

![Flat gear held on tubes between two facing plates](image.png)

- **Need:** hide a gear wheel flat between two plates as a detail
- **How it works:** Two 4x4 plates face each other underside to underside with a Technic gear lying flat between them. The holes of the gear drop over the underside tubes: the 16 tooth gear, turned 45 degrees, over two neighbouring tubes, the 24 tooth gear over four.
- **Numbers:** Gap between plates: 12 LDU with the 16 tooth gear, 16 LDU with the 24 tooth gear; overall 28 and 32 LDU high. 16 tooth gear turned 45 degrees, centred 10 and 20 LDU from the plate centre; 24 tooth gear 10 and 10. Plates 80 x 80 LDU.
- **Key parts:** 3031 4x4 plates, one upright and one inverted, enclosing the gear; 4019 16 tooth gear located on two underside tubes; 3648b 24 tooth gear located on four underside tubes
- **Mount:** Upper plate studs face up and lower plate studs face down, both free. The two plates need a column or wall at the gap height to stay apart.
- **Adapt:** Larger plates can hold several small gears side by side; the source says the larger gears cannot sit next to each other the same way. Keep the gap at 12 or 16 LDU.
- **Care:** Nothing joins the two plates to each other. The gear sits on tubes and cannot spin.

## Place it

```json
"assets": ["../../examples/techniques/0015-gear-between-plates/model.mpd"]

{"id": "gear-between-plates", "ref": "0015 - gear-24-sandwich.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [78.02, -8, 38]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0015 - gear-16-sandwich.ldr` | variant | 16 tooth gear between two plates with a 12 LDU gap. | `"under": {"stud_at": [-7.114, -4, -66.554]}`; 16 studs fit a host |
| `0015 - gear-24-sandwich.ldr` | result | 24 tooth gear between two plates with a 16 LDU gap. | `"under": {"stud_at": [78.02, -8, 38]}`; 16 studs fit a host |

Source: [brick.camp 0015](https://brick.camp/entry/gear-between-plates/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0015",
 "title": "Flat gear held on tubes between two facing plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "hide a gear wheel flat between two plates as a detail. Two 4x4 plates face each other underside to underside with a Technic gear lying flat between them. The holes of the gear drop over the underside tubes: the 16 tooth gear, turned 45 degrees, over two neighbouring tubes, the 24 tooth gear over four.",
 "aliases": ["technique:0015"],
 "families": ["technique", "mechanisms"],
 "subjects": ["gear between two plates", "visible cogwheel detail in a wall", "machinery greeble", "thin slot with teeth sticking out", "toothed edge between plates", "decorative gear layer", "steampunk cog trim"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3031", "3648b", "4019"],
 "section": "0015 - gear-24-sandwich.ldr",
 "model": "examples/techniques/0015-gear-between-plates/model.mpd",
 "model_sha256": "65a691d1779fb49b1839782768ac6b4919ffbbaf4ea8ff7703ea064b2613d5e1",
 "parts_digest": "4b6bb327622eeb35",
 "preview": "examples/techniques/0015-gear-between-plates/image.png",
 "source": "https://brick.camp/entry/gear-between-plates/"
}]
```
