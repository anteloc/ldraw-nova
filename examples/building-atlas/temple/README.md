# Jade Terrace Pavilion

Temples and East Asian pavilions · minifigure scale · 342 physical placements · 4 FILE sections.

![Reviewed home view](home.png)

[MPD](temple.mpd) · [Editable plan](scene.plan.json) · [Front](front.png) · [Top](top.png) · [Validation](validation.json) · [BOM comparison](bom-comparison.json) · [Review](visual-review.json)

## What to learn

Three diminishing roof tiers and repeated red columns establish a vertical ceremonial rhythm.

**Place details:** Keep a clear central stair and frame the entrance with paired planters.

**Avoid:** Do not describe this stylized pavilion as an accurate reconstruction of a particular culture or monument.

This is an original teaching model. The [LEGO example](https://www.lego.com/en-us/product/temple-of-airjitzu-70751) establishes the building family; its source geometry was not copied. The family labels are the atlas's practical classification, not an exhaustive official LEGO taxonomy.

## Construction

The root section places the site and named modules. `base` anchors describe underside contact planes; `roof` anchors use body-top heights. The [shared helpers](../../../ldraw_tools/architecture.py) author X/Z in studs and upward height in LDU, then emit `[20*x, -h, 20*z]`. The [generator](../generate.py) contains the composition and every reserved footprint. Inspect unfamiliar parts with `ldraw-agent part` before changing their interfaces.

| Submodel | Construction purpose |
|---|---|
| `pavilion-tiers.ldr` | Diminishing column galleries, complete floor diaphragms and broad eaves |
| `stairs-6-3.ldr` | Supported steps, 8 LDU rise and one-stud tread; front -Z |
| `flower-box-5.ldr` | Four by two stud planter with flowers; bottom Y=0 |

Render and inspect one submodel with `--section NAME --colour CODE`; replace NAME with a FILE name from this table. The [detail library](../README.md#details) supplies isolated modules with measured envelopes, local anchors and placement advice. Use the [placement guide](../../../docs/agent/guides/design-models.md#architecture) when composing a different scene.

```sh
.venv/bin/python examples/building-atlas/generate.py temple --outdir output/atlas-study --render
./ldraw-agent build examples/building-atlas/temple/scene.plan.json --output output/temple.mpd --detail summary
```

Change the generator for reproducible structural edits; changing only the emitted MPD loses the change on regeneration. The examples focus on exterior composition and interfaces. Most rooms have no furniture or internal stairs; the skyline is explicitly microscale. No vehicles, minifigures, moving mechanisms or manufacturing inventory are implied. Read the per-view observations and physical scope in the [collection review](../README.md).

## Knowledge registration

```ldraw-knowledge
[
  {
    "id": "building-atlas/temple",
    "title": "Jade Terrace Pavilion",
    "scope": "construction",
    "kind": "assembly",
    "aliases": [
      "building:temple"
    ],
    "families": [
      "building"
    ],
    "legacy_groups": [
      "examples"
    ],
    "lesson": "Three diminishing roof tiers and repeated red columns establish a vertical ceremonial rhythm. Place details: Keep a clear central stair and frame the entrance with paired planters. Avoid: Do not describe this stylized pavilion as an accurate reconstruction of a particular culture or monument.",
    "limits": "Static visual evidence only unless the linked package records specific further checks. Search eligibility does not certify fit, motion or strength. Original 2026-09 teaching model, returned from the archive on 2026-12-22 for re-evaluation: it may be replaced, improved or removed.",
    "scale": "minifigure",
    "techniques": [],
    "subjects": [
      "architecture",
      "Temples and East Asian pavilions"
    ],
    "model": "examples/building-atlas/temple/temple.mpd",
    "plan": "examples/building-atlas/temple/scene.plan.json",
    "generator": "examples/building-atlas/generate.py",
    "preview": "examples/building-atlas/temple/home.png",
    "visual_review": "examples/building-atlas/temple/visual-review.json",
    "model_sha256": "e781547e89b562fce4254794c804be6f5ea2922c171f845fc3a54513419f9968"
  }
]
```
