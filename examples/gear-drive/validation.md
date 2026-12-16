# Validation of the supported gear drive

Reviewed 2026-10-25. Source SHA-256:
`7dc910cff77cb212741f9dee7bacb6d61afa0c56c35e566108c11b7797885399`.
The generator, the Nova review and the motion run all used these same bytes.

| Check | Observed result |
|---|---|
| Source, transforms, references and BOM | Passed; 23 physical parts, 9 distinct references; Python and LeoCAD BOMs agree |
| Catalog coverage | All 9 references installed and have connector evidence; evidence is not an automatic motion profile |
| Scope | One control, two moving bodies of 6 parts each, 11 fixed support parts |
| Mechanical checks | 25 checks: 14 finite coaxial fits, 10 keyed rigid relations, 1 signed 8:24 phase relation |
| Pure motion | 97 positions across -6π…6π plus 0.731 radians; ratio `output = -input/3` |
| Blender 5.2.2 LTS | Six diagnostic poses and 33 evaluated timeline positions passed, then passed again in a fresh process |
| Lifecycle | Rebuild without leaks, two isolated copies, translated/rotated root, control clamps and source-pose restoration passed |
| Whole-model surface diagnostic | No new crossings in 41 positions, using 0.4-LDU inward shrink; same-body and touching pairs excluded |
| Gear tooth surfaces | No surface crossings in 1,019 samples over -6π…6π at 0.037-radian increments, with **zero** inward shrink |

Opened and inspected Nova home, front and top views and Blender views at input
angles 0.731 and -2.27 radians. The fixed rails remain outside the tooth band,
the large gear clears the base, shafts pass through the round holes, and bushes
remain with their shafts. The two rail caps bind the adjacent bearing bricks;
their one-stud end overhangs are intentional. No visible defect required a
source revision. The animated frames are checked numerically as well as these
selected views being inspected.

The source hierarchy intentionally describes the fixed frame and two rigid
shafts. Parts and colours are preserved in the motion manifest; there is no
regrouping during rigging. A separate adversarial Blender fixture verifies that
tampering with a keyed gear is detected with animation active and that checking
restores time, action and controls.

Limits: automatic source contact discovery is skipped; the starter declares
its complete 23-part scope directly, so the motion check reports missing discovery coverage.
The whole-model diagnostic excludes same-body pairs and touching contacts
`0/5–1/4` and `0/6–2/4`. The separate tooth test includes the actual gear pair.
Surface tests do not establish containment, manufactured fit, load capacity or
continuous collision freedom between samples. Axial and tooth backlash, bush
friction and small hub clearance are not simulated; the 24-tooth hub has
nominal clearance between the half-bush stops.

Reproduce the source review with the commands in the [README](README.md); its
records are in [review/](review/). The motion run used
[ldraw-mecha v0.5.0](https://github.com/anteloc/ldraw-mecha/tree/v0.5.0) (strict `check`, then `rig --animate --reopen`) and
two Blender diagnostics: whole-model clearance over 41 positions, and a tooth
sweep of pair `1/1`–`2/1` over -6π…6π in 0.037-radian steps with zero shrink.
Its reports are in [motion/](motion/): [check](motion/check.json),
[rig result](motion/rig-result.json), [Blender check](motion/blender-check.json)
and [after reopening](motion/blender-check-reopen.json),
[lifecycle](motion/lifecycle.json), [clearance](motion/clearance.json),
[tooth clearance](motion/tooth-clearance.json), the [motion plan](motion/plan.json),
and the posed views at [0.731](motion/pose-0731.png) and
[-2.27](motion/pose-minus227.png) radians.
