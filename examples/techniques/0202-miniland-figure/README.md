# Miniland-scale person with posable hinged arms

![Miniland-scale person with posable hinged arms](image.png)

- **Need:** a person figure larger than a minifigure, with bendable arms
- **How it works:** Legs are columns of 1 x 1 bricks joined by inverted slopes into a plate and brick torso. Each arm is a 1 x 4 hinge plate pair on a round plate whose stud sits in a Technic brick hole, so shoulder and elbow both turn; jumper plates shift the neck and head half a stud forward.
- **Numbers:** About 256 LDU tall, 3 studs wide at the torso, 2 studs deep, 36 parts. Head shifted 10 LDU forward. As posed, upper arms 15 degrees from vertical, forearms 30 degrees below level.
- **Key parts:** 2429 hinge plate base, one half of each arm; 2430 hinge plate top, the other half of each arm; 6141 round plate as shoulder pivot; 3700 Technic brick whose hole receives the shoulder; 3794b jumper giving the half-stud neck offset; 3665a inverted slope widening the hips; 3005 1 x 1 bricks forming the legs
- **Mount:** Stands on the undersides of the two feet, 40 LDU apart on the stud grid; a free stud at the front of each foot and four on the head. It faces front.
- **Adapt:** Change colours for clothing and hair; add or remove leg bricks for children or adults. Pose the arms at shoulder and elbow; keep the feet 2 studs apart.
- **Care:** The head sits on a single centre stud.

## Place it

```json
"assets": ["../../examples/techniques/0202-miniland-figure/model.mpd"]

{"id": "miniland-figure", "ref": "0202.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-25, 236, 65]}}
```

Its colours: 0 Black, 25 Orange, 14 Yellow, 6 Brown. Add `"recolour": {"0": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0202.ldr` | result | Standing person with orange top, black trousers and brown shoes. | `"on": {"socket_at": [-25, 236, 65]}`; 4 undersides fit a host |

Source: [brick.camp 0202](https://brick.camp/entry/miniland-figure/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0202",
 "title": "Miniland-scale person with posable hinged arms",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a person figure larger than a minifigure, with bendable arms. Legs are columns of 1 x 1 bricks joined by inverted slopes into a plate and brick torso. Each arm is a 1 x 4 hinge plate pair on a round plate whose stud sits in a Technic brick hole, so shoulder and elbow both turn; jumper plates shift the neck and head half a stud forward.",
 "aliases": ["technique:0202"],
 "families": ["technique", "mechanisms"],
 "subjects": ["miniland person", "small statue of a human", "larger scale character", "figure with moving arms", "brick built man", "people for a model town", "mannequin", "doll with elbows"],
 "techniques": [],
 "key_parts": ["2429", "2430", "3005", "3665a", "3700", "3794b", "6141"],
 "section": "0202.ldr",
 "model": "examples/techniques/0202-miniland-figure/model.mpd",
 "model_sha256": "2a57aa2176702a67526dfe1b1dadfb931179a99ed159bfbb02f8d91c7c6e6ed9",
 "parts_digest": "e08d869418047e0d",
 "preview": "examples/techniques/0202-miniland-figure/image.png",
 "source": "https://brick.camp/entry/miniland-figure/"
}]
```
