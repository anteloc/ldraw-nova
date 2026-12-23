# Arch of clip plates strung on a curved sausage

![Arch of clip plates strung on a curved sausage](image.png)

- **Need:** a small arch with separate angled voussoirs
- **How it works:** Three 1x1 plates with clips (4085c) grip the curved sausage (33078) as if it were a bar, so each one turns to follow the curve. Each plate carries a cheese slope (54200) on its stud, giving alternating grey and tan wedge stones.
- **Numbers:** Plates at 0 and plus/minus 30 degrees; spacing about 17 LDU along the curve; 7 parts, repeat unit of 2; size 2 studs x 2 plates x 7 plates
- **Key parts:** 33078 curved bar that sets the arch radius; 4085c clip plate that slides and rotates on the sausage; 54200 cheese slope forming the stone face
- **Mount:** Hold the sausage by its two small end tips (in a clip-sized or stud hole). The arc lies in the x-y plane, with the clips on the +z side of the sausage.
- **Adapt:** Add or remove plate-and-slope pairs along the sausage and set each tilt to the local curve. Mirror or join arcs for a Moorish arcade, alternating colours.

## Place it

```json
"assets": ["../../examples/techniques/0234-sausage-arch/model.mpd"]

{"id": "sausage-arch", "ref": "0234.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [6, -1.072, 20], "socket_axis": [0.5, 0.866025, 0.0]}}
```

Its colours: 71 Light_Bluish_Grey, 19 Tan, 4 Red. Add `"recolour": {"71": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0234.ldr` | result | Three clip plates with cheese slopes clipped along a curved sausage. | `"on": {"socket_at": [6, -1.072, 20], "socket_axis": [0.5, 0.866025, 0.0]}`; 1 underside fits a host; other parts reach 7 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |

Source: [brick.camp 0234](https://brick.camp/entry/sausage-arch/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0234",
 "title": "Arch of clip plates strung on a curved sausage",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small arch with separate angled voussoirs. Three 1x1 plates with clips (4085c) grip the curved sausage (33078) as if it were a bar, so each one turns to follow the curve. Each plate carries a cheese slope (54200) on its stud, giving alternating grey and tan wedge stones.",
 "aliases": ["technique:0234"],
 "families": ["technique", "rings"],
 "subjects": ["sausage arch", "small arch", "Moorish arch", "voussoirs", "clip on sausage", "curved bar", "tilted 1x1 plates", "small archway", "curved row of blocks", "bridge arch"],
 "techniques": ["stud tilt 30"],
 "key_parts": ["33078", "4085c", "54200"],
 "section": "0234.ldr",
 "model": "examples/techniques/0234-sausage-arch/model.mpd",
 "model_sha256": "d78000c2b28bc378c71ad4bc6eb9e85cc8169bd7ad1b287d9812f0d776be7a21",
 "parts_digest": "73bdc9bcfd95f055",
 "preview": "examples/techniques/0234-sausage-arch/image.png",
 "source": "https://brick.camp/entry/sausage-arch/"
}]
```
