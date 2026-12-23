# Nest curved arch bricks into concentric curves

![Nest curved arch bricks into concentric curves](image.png)

- **Need:** layered concentric arcs, rainbow or signal-wave shape, one stud thick
- **How it works:** The curved top of one arch part fits into the curved underside of a larger one, so two colours make a continuous double band. Arch 6060 sits inside 2339, and curved brick 6091 sits inside 6005. The nesting is by shape only; no stud joins the nested pair.
- **Numbers:** Model 7 studs long (z -10 to 130), 1 stud thick, 4 bricks high. 2339: 5 studs long, 96 high, top y=-24. 6060: 6 long, 80 high, top y=-8. 6005: 3 long, 48 high, top y=24. 6091: 2 long, 32 high, top y=40. All bottoms at y=72. Each inner part is 1 stud further in +z and 16 LDU lower than its outer part.
- **Key parts:** 2339 large outer arch (orange); 6060 large inner arch nested under 2339 (yellow); 6005 small outer arch (orange); 6091 small curved brick nested under 6005 (yellow); 3005 ruler only
- **Mount:** Upright is -y; the curves lie in the y-z plane. All four parts have their bottoms at y=72, so set them on host studs there. Free studs remain on the stepped tops and on the +z end ledges.
- **Adapt:** Use either pair alone, or mirror about the vertical for a full arch. Alternate colours for bands. Extrude by placing copies side by side in x.
- **Care:** warning-incomplete: the example is only the curve arrangement; supporting and joining parts are not shown.

## Place it

```json
"assets": ["../../examples/techniques/0092-nested-arches/model.mpd"]

{"id": "nested-arches", "ref": "0092 - large-nested-pair.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [0, 72, 0]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0092 - large-nested-pair.ldr` | result | 2339 with 6060 nested inside its curve, offset 1 stud and 2 plates | `"on": {"socket_at": [0, 72, 0]}`; 2 undersides fit a host; keep X -10 to 10, Z -10 to 130 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0092 - small-nested-pair.ldr` | result | 6005 with 6091 nested inside its curve, sitting within the large pair's opening | `"on": {"socket_at": [0, 72, 60]}`; 2 undersides fit a host; keep X -10 to 10, Z -10 to 50 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0092 - stud-ruler.ldr` | aid | L of alternating grey 1x1 bricks marking stud length along z and brick height | – |

Source: [brick.camp 0092](https://brick.camp/entry/archs-nested/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0092",
 "title": "Nest curved arch bricks into concentric curves",
 "kind": "technique",
 "scope": "construction",
 "lesson": "layered concentric arcs, rainbow or signal-wave shape, one stud thick. The curved top of one arch part fits into the curved underside of a larger one, so two colours make a continuous double band. Arch 6060 sits inside 2339, and curved brick 6091 sits inside 6005. The nesting is by shape only; no stud joins the nested pair.",
 "aliases": ["technique:0092"],
 "families": ["technique", "rings"],
 "subjects": ["nested arches", "concentric curves", "rainbow", "quarter circle bands", "curved arch bricks", "signal waves", "rounded doorway", "tunnel mouth", "thick curved arch"],
 "techniques": [],
 "key_parts": ["2339", "3005", "6005", "6060", "6091"],
 "section": "0092 - large-nested-pair.ldr",
 "model": "examples/techniques/0092-nested-arches/model.mpd",
 "model_sha256": "5a3a08095d21e26f399596c63f7990e4a0145992bab42e5656668ee0000d1714",
 "parts_digest": "cd99dcb417692dca",
 "preview": "examples/techniques/0092-nested-arches/image.png",
 "source": "https://brick.camp/entry/archs-nested/"
}]
```
