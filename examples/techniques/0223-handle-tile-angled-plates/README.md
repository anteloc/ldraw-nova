# Plates held at an angle on a handle tile

![Plates held at an angle on a handle tile](image.png)

- **Need:** a slanted small panel, such as for floor lighting
- **How it works:** Each 1 x 2 plate puts its stud into the opening of a 1 x 2 tile with handle and rests against the handle. The rear plate stands upright and the front one leans 30 degrees from upright.
- **Numbers:** Rear plate at 90 degrees from flat; front plate leaning 30 degrees from vertical, its studs pointing 30 degrees below level; 2 studs wide.
- **Key parts:** 2432 tile whose raised handle gives an upright face and a slanted face; 3023b the two plates resting on the handle, one upright and one slanted
- **Mount:** The tile's underside mounts on studs, handle up; both plates show their undersides outward.
- **Adapt:** Use only the slanted plate for a one-sided fixture, or line several tiles up for a longer slanted strip.
- **Care:** The plates are not on a regular joint and may sit loosely; both studs share the handle opening.

## Place it

```json
"assets": ["../../examples/techniques/0223-handle-tile-angled-plates/model.mpd"]

{"id": "handle-tile-angled-plates", "ref": "0223.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 23.76, -2.522]}}
```

Its colours: 14 Yellow, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0223.ldr` | result | Handle tile with an upright plate behind and a slanted plate in front. | `"on": {"socket_at": [-10, 23.76, -2.522]}`; 2 undersides fit a host |

Source: [brick.camp 0223](https://brick.camp/entry/tile-1x2-handle-angle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0223",
 "title": "Plates held at an angle on a handle tile",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a slanted small panel, such as for floor lighting. Each 1 x 2 plate puts its stud into the opening of a 1 x 2 tile with handle and rests against the handle. The rear plate stands upright and the front one leans 30 degrees from upright.",
 "aliases": ["technique:0223"],
 "families": ["technique", "angles"],
 "subjects": ["floor light", "stage spotlight", "slanted panel", "angled footlight", "small tilted screen", "lectern or control console", "30 degree plate", "tent shaped detail"],
 "techniques": ["stud tilt 30", "stud tilt 90"],
 "key_parts": ["2432", "3023b"],
 "section": "0223.ldr",
 "model": "examples/techniques/0223-handle-tile-angled-plates/model.mpd",
 "model_sha256": "48f73b02b5cd75a83d5d5305cdda550c367a3c2ba6440c9d19d77aa6ef269854",
 "parts_digest": "92cc847cfec21c87",
 "preview": "examples/techniques/0223-handle-tile-angled-plates/image.png",
 "source": "https://brick.camp/entry/tile-1x2-handle-angle/"
}]
```
