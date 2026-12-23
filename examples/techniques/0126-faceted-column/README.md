# Faceted column corner from sideways 1x2 slopes

![Faceted column corner from sideways 1x2 slopes](image.png)

- **Need:** a rounded or chamfered vertical edge using common 1x2 slopes
- **How it works:** A 1x2 brick with studs on its sides (52107) stands on end, so its studs point horizontally. On those studs sit 1x2 45-degree slopes and 1x1 bricks, on their sides, one stud each; the slopes overhang their free half and chamfer the outline. Layers alternate which side gets the slope and which the 1x1 brick.
- **Numbers:** 45-degree slope faces; layer pitch 20 LDU; repeat segment 40 LDU high, 7 parts (1x 52107, 2x 3005, 4x 3040b); model shows 3 segments, 120 LDU high; one segment is about 4 studs x 2 bricks x 2 studs; whole model turned on the vertical for display
- **Key parts:** 52107 upright core with sideways studs; 3040b sideways 45-degree slopes forming the facets; 3005 spacer brick on the side studs where no slope goes
- **Mount:** The back face of each 52107 (its underside) is left uncovered, to press onto sideways studs of the host. Free studs point outward from the slopes and 1x1 bricks on the other three faces.
- **Adapt:** Repeat every 40 LDU for height. Use any colour of 3040; the core and spacers are hidden or minor. Plain 1x2 slopes make cheap use of rare colours.
- **Care:** Nothing in the model bridges one 52107 to the next, so each segment needs to be held by the host or capped.

## Place it

```json
"assets": ["../../examples/techniques/0126-faceted-column/model.mpd"]

{"id": "faceted-column", "ref": "0126 - assembled-column.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10.321, 44.385, 132.277], "socket_axis": [-0.5, 0.0, 0.866025], "roll": 30.0}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0126 - assembled-column.ldr` | result | Three stacked segments forming the faceted column | `"on": {"socket_at": [-10.321, 44.385, 132.277], "socket_axis": [-0.5, 0.0, 0.866025], "roll": 30.0}`; 6 undersides fit a host |
| `0126 - one-segment-exploded.ldr` | exploded view | One segment pulled apart above, with clear 1x1 bricks and slopes around the red core | – |

Source: [brick.camp 0126](https://brick.camp/entry/slope-2x1-corner/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0126",
 "title": "Faceted column corner from sideways 1x2 slopes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a rounded or chamfered vertical edge using common 1x2 slopes. A 1x2 brick with studs on its sides (52107) stands on end, so its studs point horizontally. On those studs sit 1x2 45-degree slopes and 1x1 bricks, on their sides, one stud each; the slopes overhang their free half and chamfer the outline. Layers alternate which side gets the slope and which the 1x1 brick.",
 "aliases": ["technique:0126"],
 "families": ["technique", "rings"],
 "subjects": ["slope corner", "rounded column", "chamfered edge", "SNOT slopes", "1x2 slope sideways", "faceted pillar", "52107 brick", "round pillar", "rounded corner", "octagonal post"],
 "techniques": [],
 "key_parts": ["3005", "3040b", "52107"],
 "section": "0126 - assembled-column.ldr",
 "model": "examples/techniques/0126-faceted-column/model.mpd",
 "model_sha256": "e4ac4cd350c534304c7d36385142462c666ea70fa8698fa1d640326bf6220040",
 "parts_digest": "eacb25b558ba6802",
 "preview": "examples/techniques/0126-faceted-column/image.png",
 "source": "https://brick.camp/entry/slope-2x1-corner/"
}]
```
