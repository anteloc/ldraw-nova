# Flat hexagon of six triangle signs

![Flat hexagon of six triangle signs](image.png)

- **Need:** a flat hexagon platform or tabletop from triangles
- **How it works:** A bush with three axles spaced 120 degrees apart carries three pneumatic hose connectors. Each connector holds two clip-on triangular road signs side by side, so six triangles meet in the middle as a level hexagon.
- **Numbers:** 6 sides, 60 degrees per triangle, three arms at 120 degrees. About 96 x 88 LDU and 40 LDU tall; signs sit 20 LDU above the arm axis.
- **Key parts:** 57585 hub with three axles at 120 degrees; 99021 connector on each axle that carries two signs; 30259 triangular clip-on road sign forming one sixth of the hexagon
- **Mount:** Cross holes at the outer ends of the three connectors are free below the hexagon. The top is smooth and faces up.
- **Adapt:** Alternate sign colours for a wheel pattern. Keep the three arms at 120 degrees and the six triangles at 60 degrees.
- **Care:** The sign part is marked obsolete in the parts library. Small gaps show between the triangles.

## Place it

```json
"assets": ["../../examples/techniques/0169-triangle-sign-hexagon/model.mpd"]

{"id": "triangle-sign-hexagon", "ref": "0169.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 8 Dark_Grey, 7 Light_Grey. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0169.ldr` | result | A hexagon of six triangles on a three-armed hub. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0169](https://brick.camp/entry/roadsign-hexagon-on-pneumatic-connectors/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0169",
 "title": "Flat hexagon of six triangle signs",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a flat hexagon platform or tabletop from triangles. A bush with three axles spaced 120 degrees apart carries three pneumatic hose connectors. Each connector holds two clip-on triangular road signs side by side, so six triangles meet in the middle as a level hexagon.",
 "aliases": ["technique:0169"],
 "families": ["technique", "rings"],
 "subjects": ["hexagon plate", "six sided table top", "honeycomb tile", "hexagonal platform", "triangles meeting in a point", "radar or solar panel", "umbrella or parasol top", "60 degree shape"],
 "techniques": ["polygon 6"],
 "key_parts": ["30259", "57585", "99021"],
 "section": "0169.ldr",
 "model": "examples/techniques/0169-triangle-sign-hexagon/model.mpd",
 "model_sha256": "6378eb680e3f56a50fb858fcdbb94e9b99776f7592c8925e0d14688a85e12976",
 "parts_digest": "8ab789cc56442726",
 "preview": "examples/techniques/0169-triangle-sign-hexagon/image.png",
 "source": "https://brick.camp/entry/roadsign-hexagon-on-pneumatic-connectors/"
}]
```
