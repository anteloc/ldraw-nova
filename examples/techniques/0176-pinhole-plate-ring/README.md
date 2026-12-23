# Ring of 34 pinhole plates turned stud to hole

![Ring of 34 pinhole plates turned stud to hole](image.png)

- **Need:** A large thin round ring or circular frame
- **How it works:** Each 1x2 plate with a pinhole puts its hole over a stud of the neighbouring plate and is twisted a little. Repeating the same twist closes a circle, with stud directions leaning alternately to the front and the back.
- **Numbers:** 34 plates, 17 of each colour, each turned about 10.6 degrees from the last. Plate origins on a radius of about 113 LDU, about 21 LDU apart. Studs lean 45 degrees out of the ring plane, alternating. About 13 studs across and 6 plates deep.
- **Key parts:** 11458 1x2 plate with offset peg hole; the only part, its hole turns on the next plate's stud
- **Mount:** Studs or undersides left exposed around the ring are tilted 45 degrees, so fixing it to a model needs care because nothing sits square.
- **Adapt:** Turn each joint more or less to make smaller or larger rings; change the number of plates to match, keeping every turn equal.
- **Care:** The joints swivel, so the ring takes its round shape only when every turn is equal.

## Place it

```json
"assets": ["../../examples/techniques/0176-pinhole-plate-ring/model.mpd"]

{"id": "pinhole-plate-ring", "ref": "0176.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [136.663, -144.223, -504.97], "socket_axis": [-0.061628, 0.707107, -0.704417], "roll": 10.0}}
```

Its colours: 14 Yellow, 8 Dark_Grey. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0176.ldr` | result | Closed round ring of 34 plates in two alternating colours. | `"on": {"socket_at": [136.663, -144.223, -504.97], "socket_axis": [-0.061628, 0.707107, -0.704417], "roll": 10.0}`; 2 undersides fit a host; keep X -75 to 53, Z -28 to 18 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0176](https://brick.camp/entry/plate-1x2-with-pinhole-on-top-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0176",
 "title": "Ring of 34 pinhole plates turned stud to hole",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A large thin round ring or circular frame. Each 1x2 plate with a pinhole puts its hole over a stud of the neighbouring plate and is twisted a little. Repeating the same twist closes a circle, with stud directions leaning alternately to the front and the back.",
 "aliases": ["technique:0176"],
 "families": ["technique", "rings"],
 "subjects": ["large circle", "thin round ring", "porthole frame", "wreath", "circular window", "halo", "big wheel rim", "stargate portal", "round arch"],
 "techniques": ["polygon 34", "circle"],
 "key_parts": ["11458"],
 "section": "0176.ldr",
 "model": "examples/techniques/0176-pinhole-plate-ring/model.mpd",
 "model_sha256": "930e18996b2639418e0221bd48618216d56d618b50330e7fc302f27a27c1447f",
 "parts_digest": "fb4977e12dacdf46",
 "preview": "examples/techniques/0176-pinhole-plate-ring/image.png",
 "source": "https://brick.camp/entry/plate-1x2-with-pinhole-on-top-ring/"
}]
```
