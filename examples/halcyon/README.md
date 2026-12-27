# Halcyon: an original SNOT interceptor

**One original core-and-skin study, not a template.** New spaceships use SNOT by default, but no ship is the default design: compare this study with other sources ([spacecraft guide](../../docs/agent/guides/design-models.md#compare-construction-sources-before-selecting-one)) and adapt only the principles that serve the requested ship's silhouette and scale. Copy the editable design with `./ldraw-agent spaceship export halcyon --outdir output/my-ship`.

**A studs-up core supplies stud faces in five directions; the side, front and rear surfaces are modules built upright in their own frames and turned onto those faces.** The parrot, cat, F40 and B-Wing are prepared from existing models. The Halcyon is the first original design in this folder to use those lessons.

![Halcyon on its stand](halcyon.png)

| Study | Pieces | Editable source | Ready MPD |
|---|---:|---|---|
| Complete ship, stand and 16 modules | 192 | [generate.py](generate.py) → [halcyon.plan.json](halcyon.plan.json) | [halcyon.mpd](halcyon.mpd) |

```sh
.venv/bin/python examples/halcyon/generate.py
./ldraw-agent build examples/halcyon/halcyon.plan.json --output output/snot-halcyon/ai-halcyon.mpd
./ldraw-agent finalize output/snot-halcyon/ai-halcyon.mpd
./ldraw-agent review output/snot-halcyon/ai-halcyon.mpd --outdir output/snot-halcyon-review \
  --contacts all --views home front back left right top bottom
./ldraw-agent manual prepare output/snot-halcyon/ai-halcyon.mpd --section halcyon-hull.ldr \
  --outdir output/snot-halcyon-steps/halcyon-hull --views home back
```

The generator writes an ordinary plan for the existing builder; it adds no format or library code. The plan lists the modules in reading order; `finalize` puts the building steps in an order a person can follow. Ship axes follow the [spaceship guide](../../docs/agent/guides/design-models.md): X is width (starboard +X), -Z is forward, -Y is up. Y=0 is the keel underside. The ship measures 584 × 480 × 140 LDU (about 29 × 24 × 7 studs) without its stand.

![Front, back, starboard side and top](views.png)

## 1. Build the core first and expose its stud faces

The hull is a plain studs-up stack. Its one brick course uses fifteen `30414` bricks (1 × 4, side studs on one face), each yawed so its studs face the module it carries. Hull steps 5 to 7 lay it before anything covers it:

![Side-stud course: ±X faces for flanks and pod stripes (left); twelve aft studs for nozzles and aft cap (right)](core.png)

| Layer | Top Y | Contents |
|---|---:|---|
| K1–K4 | -8, -16, -24, -32 | Keel plates. K1/K3 and K2/K4 use different seams; K2/K4 bridge the core/pod joint at x=±40 |
| K5 | -40 | Only under the nose cap |
| Side-stud course | -56 | `30414` side studs at Y=-46; plain bricks elsewhere |
| Deck | -64 | Tiles, cockpit floor plate, curved pod tops |

All side studs sit at Y=-46, 10 LDU below the course top. This one height lets the flank stripe and pod stripes line up. Unrotated, `30414` has its studs on the -Z face, so yaw selects the direction: 0° faces forward, 180° faces aft, -90° faces +X and 90° faces -X.

## 2. Build each skin upright, then turn it onto a face

Each sideways module is authored as an ordinary upright stack, so plates still sit on studs and tiles still cover them. The root then rotates the whole module so its local up (-Y) faces the stud face:

![Modules in their own frames: flank and pod stripe (flat panels), nose (ship frame), intake, exhaust and cannon (stacks along their own axis)](modules.png)

| Module | Local up becomes | Seated on | Contacts |
|---|---|---|---:|
| `halcyon-flank-s/p` | ±X | three `30414` per side, x=±40 | 12 each |
| `halcyon-pod-panel-s/p` | ±X | two `30414` per pod, x=±120 | 8 each |
| `halcyon-intake` (×2) | -Z | one `30414` per pod front, Z=40 | 4 each |
| `halcyon-exhaust` (×2) | +Z | one `30414` per pod rear, Z=240 | 4 each |
| `halcyon-aft-cap` | +Z | centre `30414`, Z=240 | 4 |
| `halcyon-cannon` (×2) | -Z | one `87087` on each wing root | 1 each |

The root computes each origin as `stud - R * socket`, as in the [SNOT guide](../../docs/agent/guides/snot.md#start-from-a-real-connection). For the starboard exhaust, `R = [[1,0,0],[0,0,1],[0,-1,0]]` sends local up to +Z. The ring's socket `[10,8,-10]` becomes `[10,-10,-8]`. Seated on the stud at `[90,-46,240]`, it gives the origin `[80,-36,248]`. The intake, exhaust and cannon are rotationally symmetric about their own axes, so each is one section placed twice by translation.

The port flank uses the same parts as the starboard one, but a different proper rotation. That rotation sends local Z to the opposite world direction, so the port section puts its accent row at local Z=-10 instead of +10. Nothing is mirrored.

## 3. Module topology

```mermaid
flowchart LR
    Stand[Stand: round column] -->|4 studs into K1 underside| Hull
    Hull[Hull core: K1-K4, side-stud course, deck]
    Hull -->|12 side studs per side, x=±40| Flanks[Flank panels ×2]
    Hull -->|8 side studs per pod, x=±120| Pods[Pod stripes ×2]
    Hull -->|4 forward studs per pod, Z=40| Intakes[Intakes ×2]
    Hull -->|4 aft studs per pod, Z=240| Exhausts[Exhausts ×2]
    Hull -->|4 aft studs, Z=240| Cap[Aft cap]
    Hull -->|4 floor studs, x=±10| Canopy[30384 canopy]
    Hull ===|wedge pairs overlap one hull row per keel layer| Nose[Nose: stepped wedges + 47753]
    Hull ===|inner column between K1 core and K2| Strakes[Strakes ×2]
    Hull ===|K2 splice under each pod, 40 contacts| Wings[Wings ×2]
    Wings -->|1 forward stud, 87087| Cannons[Cannons ×2]
```

Solid arrows are sideways or upright stud faces carrying a separate module. Thick links are interleaved keel-layer bonds: the strakes, wing splices and nose wedges sit between hull plates. The nose and strakes press on from below, so they can follow the finished hull. Each wing splice is clamped from both sides: the wing goes on first, then the K1 pod plate (`k1-pod-s`, `k1-pod-p`) closes it from below. `finalize` moved those two plates from the hull to the root for that reason.

## 4. Shape without exposed studs

| Feature | Construction | Lesson |
|---|---|---|
| Nose | Handed `41769`/`41770` pairs on K1–K5, each 80 LDU long and ending one stud further forward than the layer below, under a `47753` triple-curved wedge | Overlap each wedge pair with the next layer's hull plates; the stagger also gives a rising chin |
| Strakes | Handed `3933`/`3934` 4 × 8 wing plates at K1, inner column under the narrowed hull core | They fill the gap between nose and wings, turning a T-shaped plan into an arrowhead |
| Pods | `15068` curved slopes back to back along each pod centreline, with a grey band at the rear | Two curved slopes back to back make a rounded nacelle top |
| Wings | Handed `30355`/`30356` 6 × 12 plates, fully tiled, with `44661` tip fins on the last stud row | Choose tile rectangles that reach every stud row; the diagonal edge stays a clean plate edge. The fin holds on a 1 × 2 base, and its blade slopes down to that base's level for 12 LDU behind it: give it the last row so the blade overhangs the trailing edge, never a tile or stud behind it |
| Tails | Two `2340` on the spine edges, capped with tiles | A symmetric pair avoids a one-stud offset on a 4-wide spine |

A real canopy sets the cockpit width: `30384` is four studs wide and mounts on the four inner floor studs at x=±10, Z=-130/-110. Its rim covers the two outer stud rows: it sits on the deck where it narrows to its point and passes 4 LDU above the deck further aft. Only the two inner rows behind its studs take cabin tiles (console, seat and two aft tiles). The outer studs stay bare under the glass, and the two outer studs on each side of the canopy's point stay bare beside it: no 1-wide tile fits there beside the rim.

## 5. Evidence and limits

The final review passes source and geometry checks with no errors. Python and LeoCAD BOMs both count 192 placements. The automatic contact graph is **one optimistic group** from 1,243 contacts, and each of the 16 module sections, checked alone, is also one group. The warnings are `part.alias_or_internal` (the library has moved the `41769`/`41770` nose wedges to `a` variants), `appearance.exposed_side_studs` (the 12 sideways studs on the intake rings, spinners and exhaust cores, kept as detail) and `coverage.collision_review` (curved and irregular parts have no rectangular body envelope). An exact surface interference check of every part pair finds no part passing into another. It corrected the first published version, which had the canopy rim inside six cabin tiles and each tip fin's blade inside the tile behind it (see the [review](visual-review.md#iterations)). [visual-review.md](visual-review.md) lists the images opened, the five design iterations and the remaining limits.

[tests/test_halcyon.py](../../tests/test_halcyon.py) checks two things:

- the build, finalized, is byte-identical to `halcyon.mpd` and forms one group
- each SNOT interface in section 2 has its exact contact count with zero residual

`physical_validity` remains `not_proven`. Clutch strength, the stand's balance and real colour availability are not certified. [brief.json](brief.json) records the starfighter brief with the scale, palette and module decisions filled in.

## Reuse the approach

1. Choose one side-stud height for the whole hull, so stripes and skins line up.
2. Build the core and render it before the skins; every stud face should have a planned module.
3. Author each skin upright in its own section, then seat it with `stud - R * socket`.
4. Use real handed parts; let a port section differ in arrangement instead of mirroring.
5. Stagger seams inside a module so it holds together by itself, not only through its mounts.

## Knowledge registration

```ldraw-knowledge
[
  {
    "id": "halcyon",
    "title": "Halcyon core and hull skins",
    "scope": "construction",
    "kind": "assembly",
    "aliases": [
      "snot:halcyon",
      "spaceship:halcyon"
    ],
    "families": [
      "snot",
      "spaceship"
    ],
    "legacy_groups": [
      "examples"
    ],
    "lesson": "Upright local panels rotate onto the hull’s sideways stud faces; preserve the actual handed layouts and interleaving wing splices. The cockpit section is a canopy only; its floor belongs to the hull, and cabin tiles use only the inner rows its rim leaves free. Tip fins take the last stud row so their blades overhang the edge. One core-and-skin lesson, not a default spacecraft shape.",
    "limits": "Static visual evidence only unless the linked package records specific further checks. Search eligibility does not certify fit, motion or strength.",
    "model": "examples/halcyon/halcyon.mpd",
    "plan": "examples/halcyon/halcyon.plan.json",
    "generator": "examples/halcyon/generate.py",
    "model_sha256": "7a9efdbafeebea00ed30b5f1ede78123b2909cbe6485439408ead702ddab4513",
    "techniques": [
      "snot"
    ],
    "subjects": [
      "spacecraft"
    ],
    "source_group": "authored:halcyon"
  }
]
```

## Audited section observations

These observations refer to the source hashes in the registrations. They correct earlier source descriptions and preserve static visual scope; existing numeric and export checks remain separate.

### Halcyon core and hull skins

| Source section | Opened-image observation |
|---|---|
| `halcyon.ldr` | Long-nose twin-pod interceptor with thin wings and central stand; retain as one specific core-and-skin study, remove universal spaceship default. |
| `halcyon-hull.ldr` | Plate keel and side-stud brick course carry deck, curved pod tops and twin fins. Steps 5 to 7 expose forward, side and aft stud faces. |
| `halcyon-nose.ldr` | Stepped handed wedge nose under curved cap; its wedges lie under the next keel layer, so it presses on from below after the hull. |
| `halcyon-strake-s.ldr` | Starboard thin wedge strake; root position and underside show its relationship with keel. |
| `halcyon-strake-p.ldr` | Port strake uses opposite-handed geometry; preserve authored construction and proper rotations. |
| `halcyon-wing-s.ldr` | Starboard tiled wedge wing, inner splice plate, tip fin and forward side-stud cannon mount. |
| `halcyon-wing-p.ldr` | Port tiled wedge wing with authored handed plate and splice; no reflection needed. |
| `halcyon-flank-s.ldr` | Starboard flat striped flank is turned upright onto hull side; sockets visible in isolated underside. |
| `halcyon-flank-p.ldr` | Port striped flank has different local accent arrangement so parent rotation preserves stripe placement. |
| `halcyon-pod-panel-s.ldr` | Starboard thin stripe panel covers outer pod side; one-row plate underside visible. |
| `halcyon-pod-panel-p.ldr` | Port thin stripe panel placed on opposite pod side; retain module-local coordinates. |
| `halcyon-intake.ldr` | Round plate/cylinder/cone intake stack appears twice on forward pod faces. |
| `halcyon-exhaust.ldr` | Round plate/dish/translucent-detail exhaust stack appears twice on aft pod faces. |
| `halcyon-aft-cap.ldr` | Compact grille-and-two-lights cap fills centre aft face. |
| `halcyon-cannon.ldr` | Slim cylinder-stack cannon appears twice at forward wing roots; single-stud interface is not a strength guarantee. |
| `halcyon-cockpit.ldr` | This section contains only the moulded transparent canopy. Index as canopy placement, not a furnished cockpit. |
| `halcyon-stand.ldr` | Round column on rounded-square plate supports central underside; balance and clutch strength remain unproven. |
