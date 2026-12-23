# Square column with studs on all four sides

![Square column with studs on all four sides](image.png)

- **Need:** I want a small square pillar with studs on every side
- **How it works:** Upright 1x2-1x4 brackets, each turned 90 degrees from the next, lock together by the studs of one in the underside of the next in a pinwheel. A 2x4 plate on each side sits on two bracket studs and closes the face.
- **Numbers:** Studs face four ways, 90 deg apart. Outer faces 48 x 48 LDU, 80 LDU tall. Each 2x4 plate is offset 4 LDU sideways from the axis, so the plates overlap in a pinwheel. 8 parts.
- **Key parts:** 2436a 1x2-1x4 bracket; four stood upright and rotated form the core; 3020 2x4 plate, one per side face
- **Mount:** All four sides offer 2x4 studs. Top and bottom are open with no upward studs, so mount it through side studs.
- **Adapt:** Stacked columns or longer faces follow the same 90 degree pinwheel; keep the 4 LDU sideways offset.
- **Care:** The 48 LDU width is not a whole number of studs.

## Place it

```json
"assets": ["../../examples/techniques/0006-bracket-square-column/model.mpd"]

{"id": "bracket-square-column", "ref": "0006 - square-column.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [16, -30, 10], "stud_axis": "+Z"}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0006 - square-column.ldr` | result | Four brackets in a pinwheel with a 2x4 plate on each side. | `"under": {"stud_at": [16, -30, 10], "stud_axis": "+Z"}`; 8 studs fit a host |
| `2436a.dat` | aid | One upright bracket, the starting part. | a part: `part 2436a` lists its studs and undersides |
| `0006 - bracket-pair.ldr` | segment | Two brackets joined at a right angle. | `"under": {"stud_at": [-58, -30, -94], "stud_axis": "+Z"}`; 4 studs fit a host |
| `0006 - bracket-core.ldr` | segment | Four brackets locked into the core, without side plates. | `"under": {"stud_at": [-2, -30, -70], "stud_axis": "+X"}`; 2 studs fit a host |

Source: [brick.camp 0006](https://brick.camp/entry/bracket-square/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0006",
 "title": "Square column with studs on all four sides",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I want a small square pillar with studs on every side. Upright 1x2-1x4 brackets, each turned 90 degrees from the next, lock together by the studs of one in the underside of the next in a pinwheel. A 2x4 plate on each side sits on two bracket studs and closes the face.",
 "aliases": ["technique:0006"],
 "families": ["technique", "directions"],
 "subjects": ["studs on four sides", "square pillar SNOT", "four way core", "sideways building core", "column with studs all around", "building cladding core", "tower core for panels", "90 degree pinwheel brackets"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["2436a", "3020"],
 "section": "0006 - square-column.ldr",
 "model": "examples/techniques/0006-bracket-square-column/model.mpd",
 "model_sha256": "3aaa0610937c577c5e7bfb7c26633f145b5e44c6319d6bafe40088c2b951591e",
 "parts_digest": "46ae7aa221df86e3",
 "preview": "examples/techniques/0006-bracket-square-column/image.png",
 "source": "https://brick.camp/entry/bracket-square/"
}]
```
