# Goblet with round plate gives a 3 LDU offset

![Goblet with round plate gives a 3 LDU offset](image.png)

- **Need:** raise something by a fraction of a plate
- **How it works:** A 1x1 round plate is pushed into the top of a minifig goblet. The goblet is exactly five plates tall, but the seated round plate ends 3 LDU higher than one plate step, so the stack leaves the normal plate grid.
- **Numbers:** Goblet 40 LDU tall (five plates). Top of the round plate body is 43 LDU above the goblet base, a 3 LDU lift off the plate grid.
- **Key parts:** 2343 minifig goblet, the tall cup that receives the plate; 6141 1x1 round plate seated in the cup, its top offset by 3 LDU
- **Mount:** The stud of the round plate is free on top, pointing up. The goblet stands on its round foot.
- **Adapt:** Use the goblet and plate wherever a 43 LDU level is needed beside ordinary plate stacks.
- **Care:** The offset depends on the round plate seating fully in the goblet.

## Place it

```json
"assets": ["../../examples/techniques/0165-goblet-height-offset/model.mpd"]

{"id": "goblet-height-offset", "ref": "0165 - goblet-with-round-plate.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [9, 63, 10]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0165 - goblet-with-round-plate.ldr` | result | A goblet with a 1x1 round plate seated in its cup. | `"on": {"socket_at": [9, 63, 10]}`; 1 underside fits a host |
| `0165 - plate-height-ruler.ldr` | aid | Two columns of five plates capped by a 1x2 plate, for comparing heights. | – |

Source: [brick.camp 0165](https://brick.camp/entry/minifig-goblet-offset/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0165",
 "title": "Goblet with round plate gives a 3 LDU offset",
 "kind": "technique",
 "scope": "construction",
 "lesson": "raise something by a fraction of a plate. A 1x1 round plate is pushed into the top of a minifig goblet. The goblet is exactly five plates tall, but the seated round plate ends 3 LDU higher than one plate step, so the stack leaves the normal plate grid.",
 "aliases": ["technique:0165"],
 "families": ["technique", "offsets"],
 "subjects": ["tiny height difference", "fraction of a plate step", "raise stud slightly", "goblet connection", "off grid vertical spacing", "micro adjustment with cup", "fix uneven heights", "sub plate offset"],
 "techniques": ["stud lift 3"],
 "key_parts": ["2343", "6141"],
 "section": "0165 - goblet-with-round-plate.ldr",
 "model": "examples/techniques/0165-goblet-height-offset/model.mpd",
 "model_sha256": "781b09f98bfd320d606a3d4ebc3b6ecd93fb483854790adc6bb1782fc1a615b1",
 "parts_digest": "d69bfefbc88d7755",
 "preview": "examples/techniques/0165-goblet-height-offset/image.png",
 "source": "https://brick.camp/entry/minifig-goblet-offset/"
}]
```
