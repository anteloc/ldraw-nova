# Pinwheel of four tall inverted slopes

![Pinwheel of four tall inverted slopes](image.png)

- **Need:** a windmill or pinwheel shape with four arms at right angles
- **How it works:** A 1 x 1 brick with studs on four sides, turned to face forward, holds four inverted 75 degree slopes lying flat on its side studs. Each slope's two top studs also enter the next slope, closing a rotating pinwheel.
- **Numbers:** Four arms at 90 degrees, 124 x 124 LDU overall, 20 LDU thick (the centre brick 24). 5 parts.
- **Key parts:** 2449 one tapering arm; 4733 centre hub holding all four arms
- **Mount:** The centre brick's stud faces the front and its underside the back; the narrow end of each arm has a hollow socket that takes a stud.
- **Adapt:** Recolour the arms or the hub; keep the 90 degree steps and the hub so the arms stay interlocked.
- **Care:** The way the arms lock into each other is an unusual connection.

## Place it

```json
"assets": ["../../examples/techniques/0162-slope-pinwheel/model.mpd"]

{"id": "slope-pinwheel", "ref": "0162.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-40, 89, 155]}}
```

Its colours: 14 Yellow, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0162.ldr` | result | Four tapered slope arms rotating around a red centre brick. | `"on": {"socket_at": [-40, 89, 155]}`; 1 underside fits a host; keep X -30 to 10, Z -10 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0162](https://brick.camp/entry/slope-brick-75-2x1x3-square/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0162",
 "title": "Pinwheel of four tall inverted slopes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a windmill or pinwheel shape with four arms at right angles. A 1 x 1 brick with studs on four sides, turned to face forward, holds four inverted 75 degree slopes lying flat on its side studs. Each slope's two top studs also enter the next slope, closing a rotating pinwheel.",
 "aliases": ["technique:0162"],
 "families": ["technique", "rings"],
 "subjects": ["pinwheel", "windmill sails", "four bladed fan", "propeller or rotor", "rotating star shape", "swirl ornament", "throwing star", "square spiral"],
 "techniques": ["polygon 4"],
 "key_parts": ["2449", "4733"],
 "section": "0162.ldr",
 "model": "examples/techniques/0162-slope-pinwheel/model.mpd",
 "model_sha256": "d34b772005f3f330ddf012bb64c222933e2fdf8f7610329c1b3726cc3ad8c209",
 "parts_digest": "1f4aa6354fda0eba",
 "preview": "examples/techniques/0162-slope-pinwheel/image.png",
 "source": "https://brick.camp/entry/slope-brick-75-2x1x3-square/"
}]
```
