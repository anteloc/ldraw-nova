# Make a five-point star opening inside a hinge pentagon

![Make a five-point star opening inside a hinge pentagon](image.png)

- **Need:** How do I make a small five-pointed star or pentagon?
- **How it works:** Five 1x2 locking finger hinge pieces close into a ring, each turned 72 degrees to the next, with their studs facing inward. A slope is placed on the studs of every side so the five tips point to the centre and leave a star shape.
- **Numbers:** 5 sides, 72 deg per joint (studs tilted 72 and 144 deg). Adjacent hinge part origins about 36.8 LDU apart; origin radius about 31.3 LDU. Overall about 16 plates (128 LDU) wide and high, 1 stud deep.
- **Key parts:** 30386 locking hinge piece with fingers: one per pentagon side; 3048b variant A insert: 1x2 triple slope, pyramid-like point; 3044b variant B insert: 1x2 double slope, ridged point; 54200 variant C insert: two 1x1 cheese slopes back to back per side
- **Mount:** Ring stands in the x-y plane (axis z). Hinge undersides face outward, so the bottom side (studs up, -y) can sit on two studs. All inward studs are used by the slopes.
- **Adapt:** Swap the inward slope to change the star's points and the size of the opening. The empty hinge ring alone is a small pentagon.
- **Care:** The linked source notes that such stars are tricky to attach to a model.

## Place it

```json
"assets": ["../../examples/techniques/0082-five-point-star/model.mpd"]

{"id": "five-point-star", "ref": "0082 - star-with-triple-slopes.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-44.2, 53.6, 0]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0082 - star-with-triple-slopes.ldr` | result | Left ring: five hinges with five 3048b slopes. | `"on": {"socket_at": [-44.2, 53.6, 0]}`; 2 undersides fit a host; keep X -26 to 46, Z -10 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `3048b.dat` | aid | Loose 3048b shown below the left ring to identify the insert. | a part: `part 3048b` lists its studs and undersides |
| `0082 - star-with-double-slopes.ldr` | variant | Middle ring: five hinges with five 3044b slopes. | `"on": {"socket_at": [55.8, 53.6, 93]}`; 2 undersides fit a host; keep X -26 to 46, Z -10 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `3044b.dat` | aid | Loose 3044b shown below the middle ring. | a part: `part 3044b` lists its studs and undersides |
| `0082 - star-with-cheese-slopes.ldr` | variant | Right ring: five hinges with ten 54200 cheese slopes. | `"on": {"socket_at": [155.8, 53.6, 190]}`; 2 undersides fit a host; keep X -26 to 46, Z -10 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `54200.dat` | aid | Loose 54200 shown below the right ring. | a part: `part 54200` lists its studs and undersides |

Source: [brick.camp 0082](https://brick.camp/entry/hinge-pentagon-star/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0082",
 "title": "Make a five-point star opening inside a hinge pentagon",
 "kind": "technique",
 "scope": "construction",
 "lesson": "How do I make a small five-pointed star or pentagon?. Five 1x2 locking finger hinge pieces close into a ring, each turned 72 degrees to the next, with their studs facing inward. A slope is placed on the studs of every side so the five tips point to the centre and leave a star shape.",
 "aliases": ["technique:0082"],
 "families": ["technique", "rings"],
 "subjects": ["five point star", "pentagon", "star shape", "5 sided ring", "locking hinge polygon", "small star", "72 degrees", "star window"],
 "techniques": ["stud tilt 72", "stud tilt 144", "polygon 5", "star 5"],
 "key_parts": ["30386", "3044b", "3048b", "54200"],
 "section": "0082 - star-with-triple-slopes.ldr",
 "model": "examples/techniques/0082-five-point-star/model.mpd",
 "model_sha256": "1967a6a960b4649017f27d5b7b228ed8046371114f5f3f86149e383daa9f7c9e",
 "parts_digest": "9b8f1c0df7c3d4ad",
 "preview": "examples/techniques/0082-five-point-star/image.png",
 "source": "https://brick.camp/entry/hinge-pentagon-star/"
}]
```
