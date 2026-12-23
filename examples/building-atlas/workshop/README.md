# Copperworks Repair Yard

Industrial and workshops · minifigure scale · 475 physical placements · 10 FILE sections.

![Reviewed home view](home.png)

[MPD](workshop.mpd) · [Editable plan](scene.plan.json) · [Front](front.png) · [Top](top.png) · [Validation](validation.json) · [BOM comparison](bom-comparison.json) · [Review](visual-review.json)

## What to learn

Repeated glazed roof bays and a separate utility stack communicate a workshop.

**Place details:** Keep the working yard sparse, use darker materials low down, and group equipment to one side.

**Avoid:** Do not use domestic flower boxes or a ceremonial entrance.

This is an original teaching model. The [LEGO example](https://www.lego.com/en-us/product/corner-garage-10264) establishes the building family; its source geometry was not copied. The family labels are the atlas's practical classification, not an exhaustive official LEGO taxonomy.

## Construction

The root section places the site and named modules. `base` anchors describe underside contact planes; `roof` anchors use body-top heights. The [shared helpers](../../../ldraw_tools/architecture.py) author X/Z in studs and upward height in LDU, then emit `[20*x, -h, 20*z]`. The [generator](../generate.py) contains the composition and every reserved footprint. Inspect unfamiliar parts with `ldraw-agent part` before changing their interfaces.

| Submodel | Construction purpose |
|---|---|
| `workshop-shell.ldr` | 20 by 12 stud shell with reserved door/window openings and removable roof interface |
| `window4-72-47.ldr` | Four-stud glazed bay; bottom Y=0, body height 72 LDU, front -Z |
| `door4-72-70-glazed.ldr` | Four-stud closed hinged entrance; bottom Y=0, height 144 LDU; front -Z |
| `rooflight-roof.ldr` | Three supported gable rooflight bays with contrasting trans-light-blue slope glazing |
| `roof-light-0.ldr` | Removable gabled roof: supported slope courses, contrasting gable core and tiled ridge |
| `roof-light-1.ldr` | Removable gabled roof: supported slope courses, contrasting gable core and tiled ridge |
| `roof-light-2.ldr` | Removable gabled roof: supported slope courses, contrasting gable core and tiled ridge |
| `utility-stack.ldr` | Banded industrial chimney on a 4x4 stud equipment plinth |
| `landing-beacon.ldr` | Low blue landing beacon; functional industrial lighting |

Render and inspect one submodel with `--section NAME --colour CODE`; replace NAME with a FILE name from this table. The [detail library](../README.md#details) supplies isolated modules with measured envelopes, local anchors and placement advice. Use the [placement guide](../../../docs/agent/guides/design-models.md#architecture) when composing a different scene.

```sh
.venv/bin/python examples/building-atlas/generate.py workshop --outdir output/atlas-study --render
./ldraw-agent build examples/building-atlas/workshop/scene.plan.json --output output/workshop.mpd --detail summary
```

Change the generator for reproducible structural edits; changing only the emitted MPD loses the change on regeneration. The examples focus on exterior composition and interfaces. Most rooms have no furniture or internal stairs; the skyline is explicitly microscale. No vehicles, minifigures, moving mechanisms or manufacturing inventory are implied. Read the per-view observations and physical scope in the [collection review](../README.md).

## Knowledge registration

```ldraw-knowledge
[
  {
    "id": "building-atlas/workshop",
    "title": "Copperworks Repair Yard",
    "scope": "construction",
    "kind": "assembly",
    "aliases": [
      "building:workshop"
    ],
    "families": [
      "building"
    ],
    "legacy_groups": [
      "examples"
    ],
    "lesson": "Repeated glazed roof bays and a separate utility stack communicate a workshop. Place details: Keep the working yard sparse, use darker materials low down, and group equipment to one side. Avoid: Do not use domestic flower boxes or a ceremonial entrance.",
    "limits": "Static visual evidence only unless the linked package records specific further checks. Search eligibility does not certify fit, motion or strength. Original 2026-09 teaching model, returned from the archive on 2026-12-22 for re-evaluation: it may be replaced, improved or removed.",
    "scale": "minifigure",
    "techniques": [],
    "subjects": [
      "architecture",
      "Industrial and workshops"
    ],
    "model": "examples/building-atlas/workshop/workshop.mpd",
    "plan": "examples/building-atlas/workshop/scene.plan.json",
    "generator": "examples/building-atlas/generate.py",
    "preview": "examples/building-atlas/workshop/home.png",
    "visual_review": "examples/building-atlas/workshop/visual-review.json",
    "model_sha256": "76a82b441e8e597611f430528b0de0c23a3b5d5b72ef6e0f0d8befdaef938c0e"
  }
]
```
