# Upside down flowers plugged into Technic plate holes

![Upside down flowers plugged into Technic plate holes](image.png)

- **Need:** a part facing down, centred between four studs
- **How it works:** A 1 x 1 round flower plate is turned over and its stud is pushed into a hole of the Technic plate from above. It sits centred between four studs with its underside facing up.
- **Numbers:** Studs turned 180 degrees; shifted 10 LDU from the stud grid in both directions; holes at x -20, 0 and 20 on a 2 x 4 plate (80 x 40 LDU).
- **Key parts:** 3709b Technic plate whose holes take a stud; 33291 flower plate inserted upside down by its stud
- **Mount:** The plate's underside mounts normally, studs up. Each inverted flower offers an upward socket for a bar or stud.
- **Adapt:** Use any Technic plate or brick with holes, one flower per hole; the middle hole is also free. Holes stay 20 LDU apart.

## Place it

```json
"assets": ["../../examples/techniques/0069-flower-in-plate-hole/model.mpd"]

{"id": "flower-in-plate-hole", "ref": "0069 - flower-in-plate-hole.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 16, -10]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0069 - flower-in-plate-hole.ldr` | result | 2 x 4 Technic plate with two inverted flowers in its outer holes. | `"on": {"socket_at": [-10, 16, -10]}`; 8 undersides fit a host |
| `33291.dat` | aid | One flower held above the plate, studs up, to show its shape. | a part: `part 33291` lists its studs and undersides |

Source: [brick.camp 0069](https://brick.camp/entry/flowers-in-technic-plate-holes/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0069",
 "title": "Upside down flowers plugged into Technic plate holes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a part facing down, centred between four studs. A 1 x 1 round flower plate is turned over and its stud is pushed into a hole of the Technic plate from above. It sits centred between four studs with its underside facing up.",
 "aliases": ["technique:0069"],
 "families": ["technique", "directions"],
 "subjects": ["flower decoration between studs", "half stud offset", "centred between four studs", "upside down plate", "garden detail", "stud in technic hole", "snot flowers", "rivets or round details on a plate"],
 "techniques": ["stud tilt 180", "stud shift 10"],
 "key_parts": ["33291", "3709b"],
 "section": "0069 - flower-in-plate-hole.ldr",
 "model": "examples/techniques/0069-flower-in-plate-hole/model.mpd",
 "model_sha256": "a4e1d5b6caf8fdf99145e649ff30df6001f62b4be20b9298d38724bbc0a68424",
 "parts_digest": "6b9913d7b58b76ad",
 "preview": "examples/techniques/0069-flower-in-plate-hole/image.png",
 "source": "https://brick.camp/entry/flowers-in-technic-plate-holes/"
}]
```
