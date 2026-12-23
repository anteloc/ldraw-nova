# Sixteen sided ring from two offset hinge octagons

![Sixteen sided ring from two offset hinge octagons](image.png)

- **Need:** a round studded ring with sixteen facets
- **How it works:** Eight locking hinge bricks, studs outward, close each ring into an octagon. Technic bricks plugged into four of them carry friction pins down through both layers, holding the upper ring turned 22.5 degrees from the lower one.
- **Numbers:** 8 hinge bricks per ring, 45 degrees between neighbours; rings offset 22.5 degrees, giving 16 outward directions. Layer pitch 20 LDU, 2 layers, 40 LDU high. About 166 LDU across the flats to the brick faces, about 9 studs overall. 4 pins, about 49.5 LDU from the centre.
- **Key parts:** 39893 locking hinge brick with a finger end at each side, one facet of an octagon; 32000 1 x 2 Technic brick with two holes, backs a facet and receives the pins; 4459 friction pin joining the two layers at the offset
- **Mount:** Sixteen hinge brick faces carry free studs pointing outward for cladding. The free holes of the Technic bricks take pins from above or below to fix the ring to a model.
- **Adapt:** Stack more rings, alternating the 22.5 degree turn and pinning through the Technic bricks. Keep eight hinge bricks per ring so the 45 degree locked angle closes it.
- **Care:** Lock every hinge at the same 45 degrees so both rings stay regular.

## Place it

```json
"assets": ["../../examples/techniques/0229-offset-hinge-rings/model.mpd"]

{"id": "offset-hinge-rings", "ref": "0229.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [82, -10.453, -10.547], "stud_axis": "+X"}}
```

Its colours: 72 Dark_Bluish_Grey, 71 Light_Bluish_Grey, 14 Yellow, 0 Black. Add `"recolour": {"72": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0229.ldr` | result | Two stacked octagon rings of hinge bricks, turned half a facet and pinned together. | `"under": {"stud_at": [82, -10.453, -10.547], "stud_axis": "+X"}`; 2 studs fit a host; other parts reach 7.7 LDU past it, so join through 2 stacked 1 x 1 round plates (85861) |

Source: [brick.camp 0229](https://brick.camp/entry/hinge-brick-1x2-locking-offset-rings/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0229",
 "title": "Sixteen sided ring from two offset hinge octagons",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a round studded ring with sixteen facets. Eight locking hinge bricks, studs outward, close each ring into an octagon. Technic bricks plugged into four of them carry friction pins down through both layers, holding the upper ring turned 22.5 degrees from the lower one.",
 "aliases": ["technique:0229"],
 "families": ["technique", "rings"],
 "subjects": ["16 sided circle", "round wall with studs outward", "big wheel or drum", "circular tower ring", "hinge brick octagon", "engine nacelle or barrel", "smoother circle than an octagon", "porthole or gear shape"],
 "techniques": ["polygon 16", "circle"],
 "key_parts": ["32000", "39893", "4459"],
 "section": "0229.ldr",
 "model": "examples/techniques/0229-offset-hinge-rings/model.mpd",
 "model_sha256": "193c2bc95c6ea34f27613873aa2f3d2c60f13e598ce3a76926932a43a3c36297",
 "parts_digest": "17d0b5325d4e68ce",
 "preview": "examples/techniques/0229-offset-hinge-rings/image.png",
 "source": "https://brick.camp/entry/hinge-brick-1x2-locking-offset-rings/"
}]
```
