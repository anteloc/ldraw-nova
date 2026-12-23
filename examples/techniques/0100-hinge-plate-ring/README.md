# Round ring of 72 radial hinge plates

![Round ring of 72 radial hinge plates](image.png)

- **Need:** a smooth round ring or wheel rim with fine radial spokes
- **How it works:** 72 locking hinge plates stand on edge face to face, long axes pointing outward, each turned 5 degrees from its neighbour and with its inner stud in the neighbour's underside. The faces meet at the inner end and fan apart outward, closing a circle with the fingers on the outside.
- **Numbers:** 72 parts, 5 degrees each; part origins at radius about 111 LDU; outer diameter about 15 studs (300 LDU); 1 stud (20 LDU) thick.
- **Key parts:** 44302a 1 x 2 locking hinge plate with two fingers, one radial spoke of the ring
- **Mount:** Stands in a vertical plane. No stud or underside is clearly free, so the ring is held or framed by the surrounding model.
- **Adapt:** Fewer plates make an arc of 5 degrees per part. A full ring needs 72; a different radius needs a different step and count.
- **Care:** The 5 degree turns use the play between studs and undersides, so the checks do not recognise the joints.

## Place it

```json
"assets": ["../../examples/techniques/0100-hinge-plate-ring/model.mpd"]

{"id": "hinge-plate-ring", "ref": "0100 - hinge-ring.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0100 - hinge-ring.ldr` | result | closed ring of 72 radial hinge plates in a vertical plane | see Mount: no free stud or underside that a host can reach |
| `44302a.dat` | segment | one hinge plate shown tilted in the middle of the ring | a part: `part 44302a` lists its studs and undersides |

Source: [brick.camp 0100](https://brick.camp/entry/hinge-plate-1x2-locking-2f-ring/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0100",
 "title": "Round ring of 72 radial hinge plates",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a smooth round ring or wheel rim with fine radial spokes. 72 locking hinge plates stand on edge face to face, long axes pointing outward, each turned 5 degrees from its neighbour and with its inner stud in the neighbour's underside. The faces meet at the inner end and fan apart outward, closing a circle with the fingers on the outside.",
 "aliases": ["technique:0100"],
 "families": ["technique", "rings"],
 "subjects": ["smooth circle", "round wheel rim", "gear like ring", "circular window with spokes", "sunburst round ornament", "fine curve 5 degrees", "large round portal", "turbine ring"],
 "techniques": ["polygon 72", "circle"],
 "key_parts": ["44302a"],
 "section": "0100 - hinge-ring.ldr",
 "model": "examples/techniques/0100-hinge-plate-ring/model.mpd",
 "model_sha256": "b4aebdbc011d83b2008716acc62823bdb3bf40356adf762e9213aaf24b552bc3",
 "parts_digest": "5380904e90ac7d68",
 "preview": "examples/techniques/0100-hinge-plate-ring/image.png",
 "source": "https://brick.camp/entry/hinge-plate-1x2-locking-2f-ring/"
}]
```
