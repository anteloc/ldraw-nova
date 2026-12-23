# Pinwheel square of four double inverted slopes

![Pinwheel square of four double inverted slopes](image.png)

- **Need:** small faceted square roof cap or ornament with a twisted pattern
- **How it works:** Four 1 x 2 double inverted slopes are laid as a pinwheel, each turned 90 degrees from the next, so that the end of one meets the side of the next. Their slanted faces make a swirling faceted square around a central 1 x 1 space.
- **Numbers:** 4 slopes turned 0, 90, 180 and 270 degrees; outer square 60 x 60 LDU (3 x 3 studs), 1 brick high; central space 20 x 20 LDU.
- **Key parts:** 3049b the wedge-faced 1 x 2 brick, repeated four times around the centre
- **Mount:** The four slopes are not joined to each other; each needs its own support from the parts below, on a 3 x 3 area whose middle cell may stay empty.
- **Adapt:** Repeat the square across a plane on a 60 LDU pitch, or turn all four the other way to reverse the swirl. Keep the 90 degree steps.
- **Care:** The slopes only touch each other and hold nothing together without a base.

## Place it

```json
"assets": ["../../examples/techniques/0122-pinwheel-slope-square/model.mpd"]

{"id": "pinwheel-slope-square", "ref": "0122 - pinwheel-square.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-20, 24, 30]}}
```

Its colours: 14 Yellow, 25 Orange, 4 Red, 70 Reddish_Brown. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0122 - pinwheel-square.ldr` | result | Four double inverted slopes in a 3 x 3 pinwheel, one colour each. | `"on": {"socket_at": [-20, 24, 30]}`; 8 undersides fit a host; keep X -30 to 30, Z -10 to 50 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `3049b.dat` | segment | One slope on its own, tipped to show its shape and hollow end. | a part: `part 3049b` lists its studs and undersides |

Source: [brick.camp 0122](https://brick.camp/entry/slope-2x1-double-inv-square/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0122",
 "title": "Pinwheel square of four double inverted slopes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "small faceted square roof cap or ornament with a twisted pattern. Four 1 x 2 double inverted slopes are laid as a pinwheel, each turned 90 degrees from the next, so that the end of one meets the side of the next. Their slanted faces make a swirling faceted square around a central 1 x 1 space.",
 "aliases": ["technique:0122"],
 "families": ["technique", "surfaces"],
 "subjects": ["twisted square roof", "pinwheel pattern", "faceted roof cap", "diamond relief on a floor", "swirl ornament 3 x 3", "coffered ceiling tile", "windmill pattern", "angular tower top"],
 "techniques": [],
 "key_parts": ["3049b"],
 "section": "0122 - pinwheel-square.ldr",
 "model": "examples/techniques/0122-pinwheel-slope-square/model.mpd",
 "model_sha256": "b3543061aa6d6ef7231c0ecfbc322b22c6ef1fae948ccb91044041b33f3a4346",
 "parts_digest": "df2bb8991b490a72",
 "preview": "examples/techniques/0122-pinwheel-slope-square/image.png",
 "source": "https://brick.camp/entry/slope-2x1-double-inv-square/"
}]
```
