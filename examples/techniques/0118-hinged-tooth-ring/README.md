# 24-sided toothed ring from folding hinge plates

![24-sided toothed ring from folding hinge plates](image.png)

- **Need:** a round starburst, turbine or pinwheel disc of pointed blades
- **How it works:** Two staggered layers of 1 x 4 folding hinge plates, each bent 15 degrees, bond into a closed 24-sided ring. Tooth plates on the studs of the upper layer point inward and fill the disc.
- **Numbers:** 24 hinge pairs at 15 degrees each, 12 upper and 12 lower; 24 tooth plates. Outer diameter about 345 LDU (17 to 18 studs), one brick (24 LDU) tall, small central hole.
- **Key parts:** 61406p03 long pointed tooth plate, the radial blade; 2429 hinge plate base half; 2430 hinge plate top half
- **Mount:** Tooth plate studs round the rim are free on top, and the lower hinge layer takes studs underneath. Up is -Y.
- **Adapt:** For another number of sides make each hinge angle 360 divided by that number, keeping the two layers staggered.
- **Care:** The blades lie edge to edge and nearly meet at the centre; the flexible tips may press on each other.

## Place it

```json
"assets": ["../../examples/techniques/0118-hinged-tooth-ring/model.mpd"]

{"id": "hinged-tooth-ring", "ref": "0118 - hinged-tooth-ring.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-19.796, 16, 140.243]}}
```

Its colours: 14 Yellow, 71 Light_Bluish_Grey. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0118 - hinged-tooth-ring.ldr` | result | Closed ring of hinge plates carrying 24 inward-pointing teeth. | `"on": {"socket_at": [-19.796, 16, 140.243]}`; 2 undersides fit a host; keep X -164 to 184, Z -337 to 12 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `61406p03.dat` | segment | One tooth plate shown alone. | a part: `part 61406p03` lists its studs and undersides |

Source: [brick.camp 0118](https://brick.camp/entry/plate-1x2-flex-tooth-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0118",
 "title": "24-sided toothed ring from folding hinge plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a round starburst, turbine or pinwheel disc of pointed blades. Two staggered layers of 1 x 4 folding hinge plates, each bent 15 degrees, bond into a closed 24-sided ring. Tooth plates on the studs of the upper layer point inward and fill the disc.",
 "aliases": ["technique:0118"],
 "families": ["technique", "rings"],
 "subjects": ["circular disc", "starburst", "pinwheel", "turbine blades", "sun rays", "24 sided ring", "round window", "jet engine fan"],
 "techniques": ["polygon 24", "circle"],
 "key_parts": ["2429", "2430", "61406p03"],
 "section": "0118 - hinged-tooth-ring.ldr",
 "model": "examples/techniques/0118-hinged-tooth-ring/model.mpd",
 "model_sha256": "afe4c07d34a8a6358d309ffd9f70e68935765a9029a9963020621877be8996ca",
 "parts_digest": "6ec63f963f9f12f3",
 "preview": "examples/techniques/0118-hinged-tooth-ring/image.png",
 "source": "https://brick.camp/entry/plate-1x2-flex-tooth-ring/"
}]
```
