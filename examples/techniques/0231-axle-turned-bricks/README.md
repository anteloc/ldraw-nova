# Axle turns one Technic brick sideways

![Axle turns one Technic brick sideways](image.png)

- **Need:** one stud up and one stud sideways in two bricks
- **How it works:** A short axle runs through the cross holes of two 1 x 1 Technic bricks placed face to face. The cross hole lets the second brick be fixed a quarter turn round, so its stud points sideways while the first points up.
- **Numbers:** Studs at 90 degrees. Axle 2 studs (40 LDU) long, two bricks deep. The turned brick is 20 LDU tall: tops level, bottom 4 LDU higher. Its stud face is flush with the first brick's side face, and it sticks out 4 LDU on the opposite side.
- **Key parts:** 73230 1 x 1 Technic brick with axle hole; 32062 2 long notched axle joining the two bricks
- **Mount:** The upright brick sits on studs below and keeps its top stud free; the turned brick offers a side stud.
- **Adapt:** Turn the second brick by any quarter turn to aim its stud left, right, up or down, or use a longer axle for more bricks.
- **Care:** The turned brick does not reach the base: a 4 LDU gap stays under it.

## Place it

```json
"assets": ["../../examples/techniques/0231-axle-turned-bricks/model.mpd"]

{"id": "axle-turned-bricks", "ref": "0231.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-3.33, -24, 10]}}
```

Its colours: 7 Light_Grey, 4 Red. Add `"recolour": {"7": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0231.ldr` | result | Two axle-hole bricks on one axle, one stud up and one stud sideways. | `"under": {"stud_at": [-3.33, -24, 10]}`; 1 stud fits a host |

Source: [brick.camp 0231](https://brick.camp/entry/technic-bricks-1x1-axle-hole-snot/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0231",
 "title": "Axle turns one Technic brick sideways",
 "kind": "technique",
 "scope": "construction",
 "lesson": "one stud up and one stud sideways in two bricks. A short axle runs through the cross holes of two 1 x 1 Technic bricks placed face to face. The cross hole lets the second brick be fixed a quarter turn round, so its stud points sideways while the first points up.",
 "aliases": ["technique:0231"],
 "families": ["technique", "directions"],
 "subjects": ["sideways stud using an axle", "1 x 1 SNOT brick pair", "rotate a brick by 90 degrees", "stud on the side", "headlight sideways detail", "narrow direction change", "Technic axle hole trick"],
 "techniques": ["stud tilt 90"],
 "key_parts": ["32062", "73230"],
 "section": "0231.ldr",
 "model": "examples/techniques/0231-axle-turned-bricks/model.mpd",
 "model_sha256": "69db185f42cb04413f3af47aa21672e79c8b234822c7972801b4d4aaff98123f",
 "parts_digest": "431ddbb3dcd6b576",
 "preview": "examples/techniques/0231-axle-turned-bricks/image.png",
 "source": "https://brick.camp/entry/technic-bricks-1x1-axle-hole-snot/"
}]
```
