# Technic bricks held exactly one plate apart

![Technic bricks held exactly one plate apart](image.png)

- **Need:** mount two Technic bricks face to face exactly one plate apart
- **How it works:** A half pin with a stud end sits in the rear Technic brick's hole and its stud takes the underside of a 1 x 1 round plate. The round plate's stud goes into the front brick's hole, leaving the two bricks exactly one plate apart.
- **Numbers:** Gap 8 LDU; assembly 40 wide, 24 high, 48 LDU deep; brick centres 28 LDU apart.
- **Key parts:** 3700 1 x 2 Technic brick with hole on each side of the sandwich; 4274 half pin giving a stud inside the rear hole; 6141 round 1 x 1 plate that sets the 8 LDU gap and plugs into the front hole
- **Mount:** Studs on both bricks face up and are free, as are their undersides and the outer side holes.
- **Adapt:** Use longer Technic bricks or two such joints to stop rotation; the author notes many parts can be substituted and uses it for streamliner doors.
- **Care:** A single round joint lets one brick turn about the pin unless something else holds it.

## Place it

```json
"assets": ["../../examples/techniques/0127-technic-plate-offset/model.mpd"]

{"id": "technic-plate-offset", "ref": "0127 - offset-pair.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [40, -32, 30]}}
```

Its colours: 14 Yellow, 25 Orange, 1 Blue. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0127 - offset-pair.ldr` | result | Two Technic bricks held one plate apart. | `"on": {"socket_at": [40, -32, 30]}`; 2 undersides fit a host; keep X -10 to 30, Z -38 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0127 - offset-pair-exploded.ldr` | exploded view | The same four parts pulled apart along the pin axis. | – |

Source: [brick.camp 0127](https://brick.camp/entry/technic-brick-plate-sidestud-offset/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0127",
 "title": "Technic bricks held exactly one plate apart",
 "kind": "technique",
 "scope": "construction",
 "lesson": "mount two Technic bricks face to face exactly one plate apart. A half pin with a stud end sits in the rear Technic brick's hole and its stud takes the underside of a 1 x 1 round plate. The round plate's stud goes into the front brick's hole, leaving the two bricks exactly one plate apart.",
 "aliases": ["technique:0127"],
 "families": ["technique", "offsets"],
 "subjects": ["depth offset off the stud grid", "one plate gap between bricks", "train door recess", "sidestud offset", "plate thick spacer between Technic bricks", "inset door panel", "SNOT depth adjustment", "streamliner door"],
 "techniques": ["stud shift 8"],
 "key_parts": ["3700", "4274", "6141"],
 "section": "0127 - offset-pair.ldr",
 "model": "examples/techniques/0127-technic-plate-offset/model.mpd",
 "model_sha256": "d781d97c4b038a47acf68b4da9f6781bdf94e7629284008d3726f8d5293a2ff1",
 "parts_digest": "3f98789582d6e2c0",
 "preview": "examples/techniques/0127-technic-plate-offset/image.png",
 "source": "https://brick.camp/entry/technic-brick-plate-sidestud-offset/"
}]
```
