# Promotion decision

The 2026-11 knowledge-base overhaul reviewed the boombox and promoted it to this package. Its planning files were removed on 2026-12-13. They are still in git history at commit `5e3f7b7a`: `docs/plans/knowledge-base-overhaul/snapshot/replacement-findings.md` and `promotion-checks.json`. Their section-by-section audit is identical to [visual-audit.json](../evidence/visual-audit.json), and the section table is in the [README](../README.md#section-entry-points).

## Decision, as recorded

`output/boombox/boombox.mpd` is a recognizable portable stereo. Promote its editable generator, plan, MPD, provenance and scoped evidence into one semantic example package during implementation. It provides a non-building SNOT panel/shell lesson, not a universal composition template. Document local panel coordinates, installed orientation, attachment interfaces and adaptation limits.

Existing design evidence explains the 26×6 case, 24×12 fascia, 40 LDU side-stud spacing (five plates / two stud pitches), and rear bracket courses. Preserve these measured interfaces rather than an instruction to copy the whole model. Existing checks cover 392 placements, 44 part types and 68 part/colour combinations. One optimistic group versus 185 confirmed groups is not full physical certification. Preserve the recessed speaker-socket/upper-spacer explanation, heuristic contact limits, handle attachment limits and unchecked colour availability.

## Promotion check

The generator reproduced the plan, and the rebuilt model was byte-identical to the reviewed one:

```json
{
  "id": "boombox",
  "generator_matches_plan": true,
  "rebuilt_model_sha256": "0f7d917aa9e53d46f522e17ff184c1ff620919326fee236f01dd4792b4122e2f",
  "byte_identical": true,
  "source_diagnostics": []
}
```

[boombox.mpd](../boombox.mpd) still has this SHA-256.
