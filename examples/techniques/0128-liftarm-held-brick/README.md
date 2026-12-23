# Axle holds a brick facing any of four ways

![Axle holds a brick facing any of four ways](image.png)

- **Need:** hold a 1 x 2 brick with studs up, down, forward or back
- **How it works:** A 2 long axle runs through both liftarms of the Technic brick and through the axle hole of a 1 x 2 brick between them. The cross shape locks the held brick at 90 degree steps, so its studs can face up, down, front or back.
- **Numbers:** Turns of 0, 90, 180 and 270 degrees; axle 30 LDU in front of the carrier brick's centre and 10 LDU below its top; held brick is flush when studs up, rises 4 LDU above when studs down, and when vertical reaches 10 above and 6 below.
- **Key parts:** 85943 1 x 2 Technic brick with two liftarms that form the fork; 32064a 1 x 2 brick with axle hole, the held and turned part; 32062 notched 2 long axle locking the two together
- **Mount:** The carrier brick keeps two free studs on top and a free underside; the held brick's studs or underside take further parts.
- **Adapt:** Choose the turn by refitting the axle. Keep the 90 degree steps and the 30 LDU reach of the fork.

## Place it

```json
"assets": ["../../examples/techniques/0128-liftarm-held-brick/model.mpd"]

{"id": "liftarm-held-brick", "ref": "0128 - studs-front.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [70, 24, 80]}}
```

Its colours: 71 Light_Bluish_Grey, 25 Orange, 4 Red. Add `"recolour": {"71": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0128 - studs-front.ldr` | result | Held brick standing vertical with studs facing front. | `"on": {"socket_at": [70, 24, 80]}`; 2 undersides fit a host; other parts reach 6 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |
| `0128 - studs-back.ldr` | variant | Held brick vertical with its hollow underside facing front. | `"on": {"socket_at": [80, -72, 36], "socket_axis": "-Z"}`; 2 undersides fit a host |
| `0128 - studs-up.ldr` | variant | Held brick level with studs on top. | `"on": {"socket_at": [-10, -48, 0]}`; 2 undersides fit a host; keep X -10 to 30, Z -50 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0128 - studs-down.ldr` | variant | Held brick level and upside down. | `"on": {"socket_at": [-10, 24, 0]}`; 2 undersides fit a host; keep X -10 to 30, Z -46 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0128](https://brick.camp/entry/technic-brick-with-2-liftarms-holding-axlehole-brick/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0128",
 "title": "Axle holds a brick facing any of four ways",
 "kind": "technique",
 "scope": "construction",
 "lesson": "hold a 1 x 2 brick with studs up, down, forward or back. A 2 long axle runs through both liftarms of the Technic brick and through the axle hole of a 1 x 2 brick between them. The cross shape locks the held brick at 90 degree steps, so its studs can face up, down, front or back.",
 "aliases": ["technique:0128"],
 "families": ["technique", "directions"],
 "subjects": ["sideways stud brick", "SNOT bracket with axle", "adjustable facing studs", "upside down attachment", "front facing studs", "turned brick in a fork", "spaceship greeble mount", "half stud shifted side attachment"],
 "techniques": ["stud tilt 90", "stud tilt 180", "stud shift 10"],
 "key_parts": ["32062", "32064a", "85943"],
 "section": "0128 - studs-front.ldr",
 "model": "examples/techniques/0128-liftarm-held-brick/model.mpd",
 "model_sha256": "3428fbdf6e09c5f1f07350cda0cfda1e7bc9e3bf313cc1eb45ae6e46bfcc143b",
 "parts_digest": "6c56896a553d7669",
 "preview": "examples/techniques/0128-liftarm-held-brick/image.png",
 "source": "https://brick.camp/entry/technic-brick-with-2-liftarms-holding-axlehole-brick/"
}]
```
