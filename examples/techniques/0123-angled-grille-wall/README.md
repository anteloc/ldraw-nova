# Straight wall of grille slopes at a shallow angle

![Straight wall of grille slopes at a shallow angle](image.png)

- **Need:** grille panel running at a slight angle to the stud grid
- **How it works:** Each unit is a brick with handle, a clip plate on its stud and a grille slope on the plate, all lying with studs to the front. The clip of each unit reaches onto the handle of its neighbour, and each unit sits 12 LDU further back, so the slope faces line up into one flat slanted face.
- **Numbers:** Unit pitch 40 LDU sideways and 12 LDU in depth, about 16.7 degrees (atan 12/40); 4 units span 160 LDU plus the end handle, 20 LDU high, about 84 LDU deep overall; one unit is 48 LDU deep.
- **Key parts:** 61409 2 x 1 grille slope whose sloped face takes up the stepping and gives the visible surface; 4085c 1 x 1 plate with clip that grips the neighbour's handle; 2921 1 x 1 brick with handle that carries the unit and offers the bar to the next one
- **Mount:** Each handle brick has a free underside facing rearward, and the end handle stays free; hold the row by these. The grilles face front.
- **Adapt:** Add or remove units on the 40 and 12 LDU pitch. The author notes that sliding the clip plates to the other end of the slopes makes it about one plate wider and avoids the plate at the narrow end of the last slope.
- **Care:** Unstable: the units hang together only by clips on handles.

## Place it

```json
"assets": ["../../examples/techniques/0123-angled-grille-wall/model.mpd"]

{"id": "angled-grille-wall", "ref": "0123 - angled-grille-row.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-136.679, 0, 65.536], "socket_axis": "+Z"}}
```

Its colours: 4 Red, 25 Orange, 14 Yellow. Add `"recolour": {"4": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0123 - angled-grille-row.ldr` | result | Four clipped units forming one flat grille face at a shallow angle. | `"on": {"socket_at": [-136.679, 0, 65.536], "socket_axis": "+Z"}`; 1 underside fits a host; keep X -10 to 24, Z -10 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0123 - unit-exploded.ldr` | exploded view | One unit upright and pulled apart: handle brick, clip plate, grille slope. | – |

Source: [brick.camp 0123](https://brick.camp/entry/slope-grilles-connected/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0123",
 "title": "Straight wall of grille slopes at a shallow angle",
 "kind": "technique",
 "scope": "construction",
 "lesson": "grille panel running at a slight angle to the stud grid. Each unit is a brick with handle, a clip plate on its stud and a grille slope on the plate, all lying with studs to the front. The clip of each unit reaches onto the handle of its neighbour, and each unit sits 12 LDU further back, so the slope faces line up into one flat slanted face.",
 "aliases": ["technique:0123"],
 "families": ["technique", "angles"],
 "subjects": ["angled vent wall", "slanted grille", "hull side at slight angle", "tapering radiator grille", "shallow angle wall", "streamlined side vents", "spaceship engine intake", "tapered nose panel"],
 "techniques": [],
 "key_parts": ["2921", "4085c", "61409"],
 "section": "0123 - angled-grille-row.ldr",
 "model": "examples/techniques/0123-angled-grille-wall/model.mpd",
 "model_sha256": "fb2670cf3f8180e52000e94b52482a399e58465181cc3b8d7e5ea2f0dbe28582",
 "parts_digest": "d18ab8e42c6fc642",
 "preview": "examples/techniques/0123-angled-grille-wall/image.png",
 "source": "https://brick.camp/entry/slope-grilles-connected/"
}]
```
