# Bracket shapes that turn studs sideways

![Bracket shapes that turn studs sideways](image.png)

- **Need:** Which bracket parts give sideways studs, and what sizes exist
- **How it works:** Each bracket is one moulded L-shaped part: a thin mounting plate and an upright flange with studs facing sideways. Clamp the mounting leg between plates or bricks and build onto the flange.
- **Numbers:** Studs tilted 90 deg. Sizes shown: 1x1-1x1, 1x2-1x2, 1x2-2x2 (down and up), 2x2-2x2 with hole, 1x2-1x4 and 1x2-2x4.
- **Key parts:** 2436a 1x2-1x4 bracket; 44728 1x2-2x2 bracket, flange down; 99780 1x2-1x2 bracket, flange up; 99207 1x2-2x2 bracket, flange up; 3956 2x2-2x2 bracket with holes; 93274 1x2-2x4 bracket; 42446 1x1-1x1 thin bracket with stud hole
- **Mount:** The mounting leg goes into the model's stack; the flange studs stay free facing sideways.
- **Adapt:** Choose by flange size and whether the flange goes up or down from the mounting leg.

## Place it

```json
{"id": "bracket-types", "ref": "2436a.dat", "colour": 15, "on": {"to": "SUPPORT", "stud": 0}}
```

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `2436a.dat` | result | 1x2-1x4 bracket. | a part: `part 2436a` lists its studs and undersides |
| `44728.dat` | variant | 1x2-2x2 bracket, down form. | a part: `part 44728` lists its studs and undersides |
| `99780.dat` | variant | 1x2-1x2 bracket, up form. | a part: `part 99780` lists its studs and undersides |
| `99207.dat` | variant | 1x2-2x2 bracket, up form. | a part: `part 99207` lists its studs and undersides |
| `3956.dat` | variant | 2x2-2x2 bracket with holes. | a part: `part 3956` lists its studs and undersides |
| `93274.dat` | variant | 1x2-2x4 bracket. | a part: `part 93274` lists its studs and undersides |
| `42446.dat` | variant | 1x1-1x1 thin bracket. | a part: `part 42446` lists its studs and undersides |

Source: [brick.camp 0008](https://brick.camp/entry/bracket/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0008",
 "title": "Bracket shapes that turn studs sideways",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Which bracket parts give sideways studs, and what sizes exist. Each bracket is one moulded L-shaped part: a thin mounting plate and an upright flange with studs facing sideways. Clamp the mounting leg between plates or bricks and build onto the flange.",
 "aliases": ["technique:0008"],
 "families": ["technique", "directions"],
 "subjects": ["bracket parts overview", "sideways studs part", "SNOT bracket sizes", "L shaped plate", "attach panel to side", "turn building direction 90 degrees", "up bracket and down bracket", "mount a sign on a wall"],
 "techniques": ["stud tilt 90"],
 "key_parts": ["2436a", "3956", "42446", "44728", "93274", "99207", "99780"],
 "section": "2436a.dat",
 "model": "examples/techniques/0008-bracket-types/model.mpd",
 "model_sha256": "84fbfee95130547b4717f933337205b3a490dbf2b49e3aba3ff9b5f9c2d6eb6c",
 "parts_digest": "8a36a2d677ef0d50",
 "preview": "examples/techniques/0008-bracket-types/image.png",
 "source": "https://brick.camp/entry/bracket/"
}]
```
