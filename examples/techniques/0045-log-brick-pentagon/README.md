# Pentagon of log brick walls with interlocking corners

![Pentagon of log brick walls with interlocking corners](image.png)

- **Need:** a five-sided tower or wall with 72 degree turns
- **How it works:** Five walls of 1 x 4 log bricks are each stacked with the middle course shifted one stud. At the corners the rounded log ends of neighbouring walls overlap course by course, which lets the walls meet at 72 degrees.
- **Numbers:** 5 sides, walls turned 72 degrees; wall centre lines form a pentagon of side about 80 LDU (4 studs), apothem about 55 LDU; middle course shifted 20 LDU; 3 courses (72 LDU); about 8 x 8 studs.
- **Key parts:** 30137 1 x 4 log brick whose scalloped faces and round ends nest at the angled corners
- **Mount:** Top studs of every wall and the bottom-course undersides are free, studs up; each wall needs its own attachment below.
- **Adapt:** Add courses, alternating the 20 LDU shift, for a taller tower.
- **Care:** Walls are not stud-joined to each other; only bricks within one wall connect. Two courses are the least that lock the corners.

## Place it

```json
"assets": ["../../examples/techniques/0045-log-brick-pentagon/model.mpd"]

{"id": "log-brick-pentagon", "ref": "0045.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 24, 0]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0045.ldr` | result | Closed five-sided ring of log brick walls, three courses high. | `"on": {"socket_at": [-10, 24, 0]}`; 4 undersides fit a host; keep X -58 to 99, Z -13 to 137 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0045](https://brick.camp/entry/brick-log-pentagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0045",
 "title": "Pentagon of log brick walls with interlocking corners",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a five-sided tower or wall with 72 degree turns. Five walls of 1 x 4 log bricks are each stacked with the middle course shifted one stud. At the corners the rounded log ends of neighbouring walls overlap course by course, which lets the walls meet at 72 degrees.",
 "aliases": ["technique:0045"],
 "families": ["technique", "rings"],
 "subjects": ["pentagon tower", "five sided wall", "log cabin odd angle", "round turret from logs", "well or chimney", "72 degree corner", "polygon hut"],
 "techniques": ["stud turn 72", "polygon 5"],
 "key_parts": ["30137"],
 "section": "0045.ldr",
 "model": "examples/techniques/0045-log-brick-pentagon/model.mpd",
 "model_sha256": "0edc49d5f60ee25da7e6900ce93844881f749388f049cbddbd6eefff96c3ffc3",
 "parts_digest": "8d1888c2f51d9611",
 "preview": "examples/techniques/0045-log-brick-pentagon/image.png",
 "source": "https://brick.camp/entry/brick-log-pentagon/"
}]
```
