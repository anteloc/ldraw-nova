# Aurelia Cathedral

An original Gothic cathedral and one design of the [building atlas](../README.md): twin bell towers, a ribbed blue rose window and a deep pointed portal on the west front, a long slate nave with clerestory, six flying buttresses, projecting transept chapels, and a compressed interior (central aisle, sixteen pews, raised altar). 5,394 physical placements in 31 FILE sections.

![Reviewed home view](home.png)

[MPD](cathedral.mpd) · [Editable plan](scene.plan.json) · [Front](front.png) · [Top](top.png) · [Validation](validation.json) · [BOM comparison](bom-comparison.json) · [Review](visual-review.json)

The composition is in [generate.py](generate.py); the atlas generator registers it as the `cathedral` design and writes the plan, MPD and evidence:

```sh
.venv/bin/python examples/building-atlas/generate.py cathedral --outdir output/atlas-study --render
```

The [LEGO example](https://www.lego.com/en-us/product/notre-dame-de-paris-21061) establishes the building family; its geometry was not copied, and this is not a replica of a real cathedral. The [cathedral-glazing](../../cathedral-glazing/README.md) package keeps the two standalone fittings studied here (`window-fit.*`, `rose-fit.*`); the `jev-*`, `part-board*` and `*-inspection*` files record how their parts were chosen.

## Knowledge registration

```ldraw-knowledge
[
  {
    "id": "building-atlas/cathedral",
    "title": "Aurelia Cathedral",
    "scope": "construction",
    "kind": "assembly",
    "aliases": [
      "building:cathedral"
    ],
    "families": [
      "building"
    ],
    "legacy_groups": [
      "examples"
    ],
    "lesson": "Twin bell towers frame a ribbed blue rose window and a deep pointed portal; a long slate nave, six flying buttresses and projecting transepts carry the silhouette. Place details: Keep the west front as the focal elevation; repeat lancet bays along the nave and let buttresses step down outside the aisles. Avoid: Do not present it as a replica of a real cathedral or as a physically proven build; the interior is compressed.",
    "limits": "Static visual evidence only unless the linked package records specific further checks. Search eligibility does not certify fit, motion or strength. Six door-infill parts sit half a stud off the stud lattice. Original 2026-09 teaching model, returned from the archive on 2026-12-22 for re-evaluation: it may be replaced, improved or removed.",
    "scale": "minifigure",
    "techniques": [],
    "subjects": [
      "architecture",
      "Cathedrals and Gothic churches"
    ],
    "model": "examples/building-atlas/cathedral/cathedral.mpd",
    "plan": "examples/building-atlas/cathedral/scene.plan.json",
    "generator": "examples/building-atlas/cathedral/generate.py",
    "preview": "examples/building-atlas/cathedral/home.png",
    "visual_review": "examples/building-atlas/cathedral/visual-review.json",
    "model_sha256": "a2a437ef1e4e9a4de5ea9f748c0e426711bf4f21fc61e180c57fcbc98f830643"
  }
]
```

## Audited section observations

These observations refer to the source hashes in the registrations. They correct earlier source descriptions and preserve static visual scope; existing numeric and export checks remain separate.

### Cathedral window

| Source section | Opened-image observation |
|---|---|
| `cathedral-window-fit.ldr` | Isolated fit fixture contains one repeated pointed-arch bay. Two rectangular glazed windows sit below a large OPEN upper arch; do not describe fully glazed Gothic window. |
| `cathedral-window-fit-bay.ldr` | White paired arches, side posts and upper fill surround two tan framed printed panes; actual fixture and four cathedral wall contexts checked. Consolidate as one six-stud bay lesson. |

### Cathedral rose

| Source section | Opened-image observation |
|---|---|
| `cathedral-rose-fit.ldr` | Rose motif plus rear side-stud support brick; supports a narrow mounting lesson, not a whole cathedral endorsement. |
| `cathedral-rose.ldr` | Transparent blue round backing, white radial dish and transparent amber centre tile; appears above west-front entrance. Decorative applied motif, not a demonstrated through-wall opening. |
