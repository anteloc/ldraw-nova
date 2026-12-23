# Working 15-tile sliding puzzle with captive pieces

![Working 15-tile sliding puzzle with captive pieces](image.png)

- **Need:** A sliding tile puzzle whose pieces cannot fall out
- **How it works:** Each piece is two 2x2 jumper plates and a 2x2 printed tile, the upper jumper shifted half a stud diagonally so it sticks out on two sides and is recessed on the other two. Neighbouring pieces hook under each other, and the frame has grooves on two sides and door-rail lips on the other two to match.
- **Numbers:** 4 x 4 positions at 40 LDU pitch, 15 pieces and one gap; tongue layer offset 10 LDU in both directions; floor 160 x 160 LDU; frame 200 x 200 LDU (10 x 10 studs), 48 LDU tall, rim 8 LDU above the pieces.
- **Key parts:** 87580 two per piece: bottom slider and offset tongue layer; 3068b white floor the pieces slide on; 2653 grooved brick receiving the tongues; 32028 door-rail plate giving the lip on the opposite sides
- **Mount:** The base underside is free, so it sits on a table or plate; the top is the play area with a tiled rim.
- **Adapt:** Change the grid in 40 LDU steps per piece, keeping the floor tiled, the 10 LDU offset and matching groove and lip sides. Any printed or coloured 2x2 tiles make the picture.
- **Care:** One position must stay empty. Fit the pieces before closing the frame.

## Place it

```json
"assets": ["../../examples/techniques/0249-sliding-puzzle/model.mpd"]

{"id": "sliding-puzzle", "ref": "0249.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 0, -10]}}
```

Its colours: 71 Light_Bluish_Grey, 15 White, 0 Black, 19 Tan. Add `"recolour": {"71": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0249.ldr` | result | Framed 4x4 sliding puzzle with printed tiles and one empty space. | `"on": {"socket_at": [-10, 0, -10]}`; 100 undersides fit a host |

Source: [brick.camp 0249](https://brick.camp/entry/sliding-puzzle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0249",
 "title": "Working 15-tile sliding puzzle with captive pieces",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A sliding tile puzzle whose pieces cannot fall out. Each piece is two 2x2 jumper plates and a 2x2 printed tile, the upper jumper shifted half a stud diagonally so it sticks out on two sides and is recessed on the other two. Neighbouring pieces hook under each other, and the frame has grooves on two sides and door-rail lips on the other two to match.",
 "aliases": ["technique:0249"],
 "families": ["technique", "mechanisms"],
 "subjects": ["sliding puzzle", "15 puzzle", "moving tiles game", "tongue and groove slider", "captive sliding pieces", "number puzzle toy", "sliding panel mechanism"],
 "techniques": [],
 "key_parts": ["2653", "3068b", "32028", "87580"],
 "section": "0249.ldr",
 "model": "examples/techniques/0249-sliding-puzzle/model.mpd",
 "model_sha256": "271ce7a20d30fa1e6a4bae87c9842a27e5acb8d2dff19b8c755c151bdede80d5",
 "parts_digest": "f525da70f527e21b",
 "preview": "examples/techniques/0249-sliding-puzzle/image.png",
 "source": "https://brick.camp/entry/sliding-puzzle/"
}]
```
