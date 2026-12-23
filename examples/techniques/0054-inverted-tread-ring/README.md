# Large ring from chain tread links, inside out

![Large ring from chain tread links, inside out](image.png)

- **Need:** big thin circular ring or tyre from tread links
- **How it works:** Wide chain tread links snap bar into clip to one another and close on themselves with the treads' top face turned inward. Each hinge turns a few degrees, so the chain becomes a large round ring.
- **Numbers:** 44 links in the model, about 8 degrees per joint (two joints turn 12), link pitch 30 LDU. Link origins about 426 LDU across; about 22 x 22 studs and 5 studs wide.
- **Key parts:** 57518 5 wide tread link; its bar snaps into the next link's clip
- **Mount:** No studs are joined; the holes in the links are free for attachment. The ring stands upright with its axis along X.
- **Adapt:** Add or remove links to change the diameter, at 30 LDU of circumference each; the turn per joint is 360 divided by the link count.
- **Care:** brick.camp names 45 links; the model has 44. The joints are hinges, so the ring needs support to stay round.

## Place it

```json
"assets": ["../../examples/techniques/0054-inverted-tread-ring/model.mpd"]

{"id": "inverted-tread-ring", "ref": "0054.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 72 Dark_Bluish_Grey. Add `"recolour": {"72": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0054.ldr` | result | Closed upright ring of tread links with top faces inward. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0054](https://brick.camp/entry/link-tread-ring-inverted/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0054",
 "title": "Large ring from chain tread links, inside out",
 "kind": "technique",
 "scope": "construction",
 "lesson": "big thin circular ring or tyre from tread links. Wide chain tread links snap bar into clip to one another and close on themselves with the treads' top face turned inward. Each hinge turns a few degrees, so the chain becomes a large round ring.",
 "aliases": ["technique:0054"],
 "families": ["technique", "rings"],
 "subjects": ["large ring", "big circle", "hoop", "giant wheel rim", "stargate or portal", "round window frame", "space station ring", "thin cylinder", "chain loop"],
 "techniques": ["polygon 45", "circle"],
 "key_parts": ["57518"],
 "section": "0054.ldr",
 "model": "examples/techniques/0054-inverted-tread-ring/model.mpd",
 "model_sha256": "a1f7f0c3ade9497866d79f734d50344d2a9f24f941d1070033825a4678f6b5ee",
 "parts_digest": "155c5344ddace65e",
 "preview": "examples/techniques/0054-inverted-tread-ring/image.png",
 "source": "https://brick.camp/entry/link-tread-ring-inverted/"
}]
```
