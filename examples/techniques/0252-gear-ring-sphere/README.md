# Openwork sphere from twelve quarter gear rings

![Openwork sphere from twelve quarter gear rings](image.png)

- **Need:** a large hollow wireframe ball or globe
- **How it works:** Twelve quarter gear rings make three great circles at right angles. Where two circles cross, a hub of Technic cross blocks and axles holds the four ring ends, with half bushes on the axle ends and a small 1 x 1 cap filling the crossing.
- **Numbers:** 3 circles of 4 quarters each, 6 hubs; about 460 LDU (23 studs) across; hubs sit on the three axes; 126 parts.
- **Key parts:** 24121 quarter gear ring forming the arcs of the sphere; 32184 cross block at the core and arms of each hub; 42003 cross block arm of each hub; 4519 axles tying the hub blocks together; 32123a half bushes on the hub axle ends at the rings; 3005 1 x 1 brick filling the crossing; 3070b tile capping the crossing
- **Mount:** No open stud surface to build on; hang it or support it through the holes in the rings, or by adding parts to a hub. One axis runs straight up through a hub.
- **Adapt:** Keep all six hubs identical and the three circles perpendicular. Ring colour can change. A different ring size needs quarter rings with matching ends; the hub stays.
- **Care:** Hollow and large; the six hubs carry all the joints.

## Place it

```json
"assets": ["../../examples/techniques/0252-gear-ring-sphere/model.mpd"]

{"id": "gear-ring-sphere", "ref": "0252.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 71 Light_Bluish_Grey, 72 Dark_Bluish_Grey, 1 Blue, 4 Red, 0 Black. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0252.ldr` | result | Complete openwork sphere: three perpendicular circles of quarter rings joined at six hubs. | see Mount: no free stud or underside that a host can reach |
| `0252 - connector.ldr` | segment | One hub of cross blocks, axles and pins that joins four ring ends. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0252](https://brick.camp/entry/gear-rack-sphere/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0252",
 "title": "Openwork sphere from twelve quarter gear rings",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a large hollow wireframe ball or globe. Twelve quarter gear rings make three great circles at right angles. Where two circles cross, a hub of Technic cross blocks and axles holds the four ring ends, with half bushes on the axle ends and a small 1 x 1 cap filling the crossing.",
 "aliases": ["technique:0252"],
 "families": ["technique", "solids"],
 "subjects": ["sphere", "wireframe ball", "globe frame", "armillary sphere", "gyroscope cage", "hollow Technic ball", "orbit rings", "round ornament"],
 "techniques": ["sphere"],
 "key_parts": ["24121", "3005", "3070b", "32123a", "32184", "42003", "4519"],
 "section": "0252.ldr",
 "model": "examples/techniques/0252-gear-ring-sphere/model.mpd",
 "model_sha256": "efc6f51f1a2563831520ab395ad946efb967f796a67c486563c389774d206e68",
 "parts_digest": "90ebc0c3665a2a23",
 "preview": "examples/techniques/0252-gear-ring-sphere/image.png",
 "source": "https://brick.camp/entry/gear-rack-sphere/"
}]
```
