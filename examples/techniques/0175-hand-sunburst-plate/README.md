# Sunburst ring of 15 minifig hands on a dinner plate

![Sunburst ring of 15 minifig hands on a dinner plate](image.png)

- **Need:** A small sun, flower or gear rim with many rays
- **How it works:** Fifteen minifig hands grip the thin rim of a minifig dinner plate side by side. Their wrist pegs point outward as evenly spaced rays.
- **Numbers:** 15 rays, 24 degrees apart. Hands about 37 LDU from the centre. About 5 studs (100 LDU) across and 1 brick high.
- **Key parts:** 6256 dinner plate; its rim is what the hands grip; 3820 minifig hand; its clip holds the rim, its wrist peg is a ray
- **Mount:** The hands and plate have no studs; fix it by the plate's centre or underside, or put the wrist pegs into holes. Shown lying flat.
- **Adapt:** Turn the hands to change the ray look or use another colour. A smaller or larger round rim changes how many hands fit; here 15 fill it.
- **Care:** The hands are packed tightly around the rim.

## Place it

```json
"assets": ["../../examples/techniques/0175-hand-sunburst-plate/model.mpd"]

{"id": "hand-sunburst-plate", "ref": "0175.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 21, 26]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0175.ldr` | result | Dinner plate ringed by 15 hands, pegs pointing outward. | `"on": {"socket_at": [-10, 21, 26]}`; 4 undersides fit a host; keep X -20 to 40, Z -20 to 40 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0175](https://brick.camp/entry/minifig-hands-on-dinner-plate/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0175",
 "title": "Sunburst ring of 15 minifig hands on a dinner plate",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A small sun, flower or gear rim with many rays. Fifteen minifig hands grip the thin rim of a minifig dinner plate side by side. Their wrist pegs point outward as evenly spaced rays.",
 "aliases": ["technique:0175"],
 "families": ["technique", "rings"],
 "subjects": ["sun decoration", "sunburst", "flower head", "15 pointed star", "spiky ring", "radial ornament", "chandelier", "gear like wheel"],
 "techniques": ["polygon 15", "star 15"],
 "key_parts": ["3820", "6256"],
 "section": "0175.ldr",
 "model": "examples/techniques/0175-hand-sunburst-plate/model.mpd",
 "model_sha256": "1ba257091e06eecabba4c87f1da608f5604536bc76eaa0d7b8e87d18c137fc20",
 "parts_digest": "f1d5ce85c5c9abac",
 "preview": "examples/techniques/0175-hand-sunburst-plate/image.png",
 "source": "https://brick.camp/entry/minifig-hands-on-dinner-plate/"
}]
```
