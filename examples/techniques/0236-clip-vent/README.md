# Vent grille made from opposing clips

![Vent grille made from opposing clips](image.png)

- **Need:** A small detailed vent or grille with rounded slots
- **How it works:** Tiles with clips sit on top of a brick with side studs, and U-clip plates are carried on each long side by plates built sideways. The clips line up face to face, and their curved jaws outline a row of oval openings.
- **Numbers:** About 40 LDU wide, 76 LDU long and 48 LDU (6 plates) high; two clip columns 20 LDU apart; end clip plate centres 56 LDU apart and 10 LDU higher than the clip tiles.
- **Key parts:** 2555 Tiles with clip that form the middle of the grille; 4085c Plates with U-clip that form the two ends; 52107 Brick with side studs as the core; 99206 Side plates that carry the end clips on their studs; 3023b Upright plates packing the brick sides
- **Mount:** The core brick's underside and the lower edges of the side plates are at the bottom; studs on the end clip plates face up and are free.
- **Adapt:** Widen by placing more columns side by side at 20 LDU pitch. Recess it into a wall or hull so only the clips show.
- **Care:** The side plates sit half a stud off the core: the pin under a 1 x 2 plate goes into a hollow side stud, which the checks do not recognise as a joint.

## Place it

```json
"assets": ["../../examples/techniques/0236-clip-vent/model.mpd"]

{"id": "clip-vent", "ref": "0236 - clip-vent.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, -2.571, -2.429]}}
```

Its colours: 71 Light_Bluish_Grey, 0 Black. Add `"recolour": {"71": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0236 - clip-vent.ldr` | result | Grey finished vent: clip tiles in the middle, clip plates at both ends. | `"on": {"socket_at": [-10, -2.571, -2.429]}`; 2 undersides fit a host; other parts reach 6 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |
| `0236 - partly-built-vent.ldr` | segment | Coloured partial build showing the core, side plates and one end clip. | `"on": {"socket_at": [60, -2.571, -11.429]}`; 2 undersides fit a host; other parts reach 6 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |

Source: [brick.camp 0236](https://brick.camp/entry/clip-vent-pattern/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0236",
 "title": "Vent grille made from opposing clips",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A small detailed vent or grille with rounded slots. Tiles with clips sit on top of a brick with side studs, and U-clip plates are carried on each long side by plates built sideways. The clips line up face to face, and their curved jaws outline a row of oval openings.",
 "aliases": ["technique:0236"],
 "families": ["technique", "surfaces"],
 "subjects": ["air vent greeble", "spaceship engine grille", "radiator grill detail", "oval slots in surface", "clip pattern texture", "sci-fi panel detail", "ventilation cover 2 wide"],
 "techniques": ["ellipse"],
 "key_parts": ["2555", "3023b", "4085c", "52107", "99206"],
 "section": "0236 - clip-vent.ldr",
 "model": "examples/techniques/0236-clip-vent/model.mpd",
 "model_sha256": "e153fbf341b03311e49527c5d5a6f7812553ff8d667d46d5d073bf748bd9acb1",
 "parts_digest": "a490143cf57397fb",
 "preview": "examples/techniques/0236-clip-vent/image.png",
 "source": "https://brick.camp/entry/clip-vent-pattern/"
}]
```
