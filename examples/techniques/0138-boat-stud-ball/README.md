# Small ball from six boat studs around a core

![Small ball from six boat studs around a core](image.png)

- **Need:** Small smooth ball or sphere about two studs wide
- **How it works:** A 1 x 1 brick with side studs is the core, and a flower plate on each of its six faces carries a 2 x 2 domed dish. The dish's centre peg seats in the plate, so the six domes face outward and approximate a sphere.
- **Numbers:** 6 faces at 90 degrees; 13 parts; about 56 LDU (7 plates) each way; each dish is placed about 19 LDU from the core centre.
- **Key parts:** 2654a domed face of the ball, one per side; 33291 spacer between core and dish on each face; 4733 core with studs on four sides and top, plus its underside
- **Mount:** All six faces are covered, so no stud is left free. To mount it, omit one face's dish and plate and use that stud or the core's underside; up is free to choose.
- **Adapt:** Change dish colours per face, or drop faces where the ball is half sunk into a model. The size is set by the core and 2 x 2 dishes.
- **Care:** Not a perfect sphere: small openings remain between the domes, and the dish pegs overlap the flower plates slightly.

## Place it

```json
"assets": ["../../examples/techniques/0138-boat-stud-ball/model.mpd"]

{"id": "boat-stud-ball", "ref": "0138 - boat-stud-ball.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0138 - boat-stud-ball.ldr` | result | Closed ball with six dome faces around the hidden core. | see Mount: no free stud or underside that a host can reach |
| `0138 - ball-exploded.ldr` | exploded view | Core with three of the six dish and plate pairs pulled away. | – |

Source: [brick.camp 0138](https://brick.camp/entry/boat-studs-ball-with-flower-plates/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0138",
 "title": "Small ball from six boat studs around a core",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Small smooth ball or sphere about two studs wide. A 1 x 1 brick with side studs is the core, and a flower plate on each of its six faces carries a 2 x 2 domed dish. The dish's centre peg seats in the plate, so the six domes face outward and approximate a sphere.",
 "aliases": ["technique:0138"],
 "families": ["technique", "solids"],
 "subjects": ["small ball", "tiny sphere", "cannon ball or bauble", "planet or globe", "2 stud round ball", "rounded cube shape", "robot head or joint", "snow ball"],
 "techniques": ["polyhedron 6", "sphere"],
 "key_parts": ["2654a", "33291", "4733"],
 "section": "0138 - boat-stud-ball.ldr",
 "model": "examples/techniques/0138-boat-stud-ball/model.mpd",
 "model_sha256": "23eaea9c9dacedc30359b71d04e5cc14345ab659f60680cc8389f532ce1f1d9b",
 "parts_digest": "9e3ad8c3e0fce204",
 "preview": "examples/techniques/0138-boat-stud-ball/image.png",
 "source": "https://brick.camp/entry/boat-studs-ball-with-flower-plates/"
}]
```
