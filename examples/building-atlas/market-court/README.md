# Marigold Market Court

Commercial and hospitality · minifigure scale · 712 physical placements · 10 FILE sections.

![Reviewed home view](home.png)

[MPD](market-court.mpd) · [Editable plan](scene.plan.json) · [Front](front.png) · [Top](top.png) · [Validation](validation.json) · [BOM comparison](bom-comparison.json) · [Review](visual-review.json)

## What to learn

Two different shops and a produce stall share one pedestrian court.

**Place details:** Keep the middle court open; repeat cream trim but vary roof colour and storefront width.

**Avoid:** Do not mirror every detail or fill the court with furniture.

This is an original teaching model. The [LEGO example](https://www.lego.com/en-us/product/main-street-31141) establishes the building family; its source geometry was not copied. The family labels are the atlas's practical classification, not an exhaustive official LEGO taxonomy.

## Construction

The root section places the site and named modules. `base` anchors describe underside contact planes; `roof` anchors use body-top heights. The [shared helpers](../../../ldraw_tools/architecture.py) author X/Z in studs and upward height in LDU, then emit `[20*x, -h, 20*z]`. The [generator](../generate.py) contains the composition and every reserved footprint. Inspect unfamiliar parts with `ldraw-agent part` before changing their interfaces.

| Submodel | Construction purpose |
|---|---|
| `bakery.ldr` | 10 by 12 stud shell with reserved door/window openings and removable roof interface |
| `door4-19-70-glazed.ldr` | Four-stud closed hinged entrance; bottom Y=0, height 144 LDU; front -Z |
| `window4-19-47.ldr` | Four-stud glazed bay; bottom Y=0, body height 72 LDU, front -Z |
| `bakery-roof.ldr` | Removable gabled roof: supported slope courses, contrasting gable core and tiled ridge |
| `tea-shop.ldr` | 10 by 10 stud shell with reserved door/window openings and removable roof interface |
| `tea-shop-roof.ldr` | Removable gabled roof: supported slope courses, contrasting gable core and tiled ridge |
| `produce-stall.ldr` | Four-stud market stall; supported counter, posts and striped canopy |
| `fluted-lamp.ldr` | Fluted lamppost with warm lantern; bottom Y=0, 2x2 stud foot |
| `bench-70.ldr` | Four-stud garden/platform bench; bottom Y=0; front -Z |

Render and inspect one submodel with `--section NAME --colour CODE`; replace NAME with a FILE name from this table. The [detail library](../README.md#details) supplies isolated modules with measured envelopes, local anchors and placement advice. Use the [placement guide](../../../docs/agent/guides/design-models.md#architecture) when composing a different scene.

```sh
.venv/bin/python examples/building-atlas/generate.py market-court --outdir output/atlas-study --render
./ldraw-agent build examples/building-atlas/market-court/scene.plan.json --output output/market-court.mpd --detail summary
```

Change the generator for reproducible structural edits; changing only the emitted MPD loses the change on regeneration. The examples focus on exterior composition and interfaces. Most rooms have no furniture or internal stairs; the skyline is explicitly microscale. No vehicles, minifigures, moving mechanisms or manufacturing inventory are implied. Read the per-view observations and physical scope in the [collection review](../README.md).

## Knowledge registration

```ldraw-knowledge
[
  {
    "id": "building-atlas/market-court",
    "title": "Marigold Market Court",
    "scope": "construction",
    "kind": "assembly",
    "aliases": [
      "building:market-court"
    ],
    "families": [
      "building"
    ],
    "legacy_groups": [
      "examples"
    ],
    "lesson": "Two different shops and a produce stall share one pedestrian court. Place details: Keep the middle court open; repeat cream trim but vary roof colour and storefront width. Avoid: Do not mirror every detail or fill the court with furniture.",
    "limits": "Static visual evidence only unless the linked package records specific further checks. Search eligibility does not certify fit, motion or strength. Original 2026-09 teaching model, returned from the archive on 2026-12-22 for re-evaluation: it may be replaced, improved or removed.",
    "scale": "minifigure",
    "techniques": [],
    "subjects": [
      "architecture",
      "Commercial and hospitality"
    ],
    "model": "examples/building-atlas/market-court/market-court.mpd",
    "plan": "examples/building-atlas/market-court/scene.plan.json",
    "generator": "examples/building-atlas/generate.py",
    "preview": "examples/building-atlas/market-court/home.png",
    "visual_review": "examples/building-atlas/market-court/visual-review.json",
    "model_sha256": "ba5abfca6dfb90a3fa95aeada3cbbb1314dea1a110c54fdffd6858851cdd175c"
  }
]
```
