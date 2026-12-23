# Jumper plates move one stud half a stud over

![Jumper plates move one stud half a stud over](image.png)

- **Need:** Put a stud or part half a stud off the normal grid
- **How it works:** A jumper plate has a single stud in the middle of its top instead of one stud per position. Whatever sits on that stud is centred on the plate, half a stud off the grid of the plate underneath.
- **Numbers:** Stud shifted 10 LDU: in one direction on the 1x2, in both directions on the 2x2. 1x2 jumper is 40 x 20 LDU, 2x2 jumper 40 x 40 LDU, both 8 LDU high.
- **Key parts:** 3794b 1x2 jumper: shifts 10 LDU along its length; 87580 2x2 jumper: centre stud shifted 10 LDU in both directions
- **Mount:** The underside sits on normal studs; the single centre stud on top is free, studs up.
- **Adapt:** Use the 1x2 to shift in one direction, the 2x2 to shift in two. Stack jumpers to alternate between on-grid and half-stud positions.

## Place it

```json
{"id": "jumper-offset", "ref": "3794b.dat", "colour": 15, "on": {"to": "SUPPORT", "stud": 0}}
```

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `3794b.dat` | result | 1x2 plate with one centre stud. | a part: `part 3794b` lists its studs and undersides |
| `87580.dat` | variant | 2x2 plate with one centre stud, shifting in two directions. | a part: `part 87580` lists its studs and undersides |

Source: [brick.camp 0147](https://brick.camp/entry/jumper/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0147",
 "title": "Jumper plates move one stud half a stud over",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Put a stud or part half a stud off the normal grid. A jumper plate has a single stud in the middle of its top instead of one stud per position. Whatever sits on that stud is centred on the plate, half a stud off the grid of the plate underneath.",
 "aliases": ["technique:0147"],
 "families": ["technique", "offsets"],
 "subjects": ["half stud offset", "centre something on an even width", "middle stud on a two wide wall", "off grid detail", "single stud plate", "emblem in the middle", "shift a window by half a stud"],
 "techniques": ["stud shift 10"],
 "key_parts": ["3794b", "87580"],
 "section": "3794b.dat",
 "model": "examples/techniques/0147-jumper-offset/model.mpd",
 "model_sha256": "0a5f147642113594c038d38e14cd78e639f3e056aebc71b57d4f49740b3912a1",
 "parts_digest": "46d0e5fa6bcfc27e",
 "preview": "examples/techniques/0147-jumper-offset/image.png",
 "source": "https://brick.camp/entry/jumper/"
}]
```
