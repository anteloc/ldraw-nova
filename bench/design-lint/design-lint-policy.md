# When can Nova relax rectangular merge verification?

**The connector check stops too early. The collision check still matters.** All 276 Copper Bean proposals reported as `unverified_mating_site` failed the same test on the original construction. A matched neighbour was outside the linter’s list of plain rectangles. A hypothetical trial preserved the measured connector evidence in 250 cases. The other 26 lost confidence. All 276 had an unresolved collision envelope, including the 250 with equivalent connectors. Relaxing connector verification alone adds **zero suggestions** across the seven models.

**The shared-support requirement misses some plausible improvements.** A step-local path through plain parts with two confirmed stud seats on every link recovers one particularly clear example. Two black chassis plates in the pickup can be combined underneath the body, preserving 32 confirmed sites. Allowing other part families on the path adds eight Copper Bean paving pairs. All eight paths use the 32×32 baseplate, and each merge removes a paving joint. The evidence supports different conclusions about the usefulness of those suggestions.

The study covers all **489** enumerated pairs, including all **429** on Copper Bean. All seven baselines passed Nova validation. The production decisions were 139 accepted, 15 rejected and 335 unassessed. Each alternative extends the 139 existing suggestions. The numbers below count proposals considered independently, including overlapping alternatives that cannot all be applied together. [Candidate evidence and source locations](design-lint-policy-evidence.json.gz) · [Study implementation](../../bench/design_lint_policy.py)

The archived study and its original rule can be reproduced together at commit `1783f21e`. See the [production revision and evaluation](design-lint-revised.md) for the policy adopted afterwards.

## Why the 276 stopped

The native matcher had already reported contacts and the implicated neighbours had complete connector metadata. Production calls `seats` before constructing the replacement. It checks each matched feature on **both** occurrences against a local stud grid. The first instruction in `grid_site` rejects any part number outside `FAMILY`. Thus a baseplate stud and an off-centre socket would receive the same diagnostic. In this corpus, all 754 failing original site checks were catalogue membership checks on a stationary peer. There were no additional measured failures of member grid, centre coincidence or axis opposition on these contacts. An unlisted peer has no reviewed grid under this policy. [Production rule](../../ldraw_tools/design_lint.py)

| First blocking peer | Proposals | Members → replacement, by first block | All blocked original contacts with this peer, by member endpoint and grade |
|---|---:|---|---|
| 3811, 32×32 baseplate | 229 | 210 pairs of 3070b → 3069b, 15 of 3068b → 87079, 2 of 3005 → 3004, 2 of 3020 → 3031 | 580 sockets on baseplate studs, 152 confirmed and 428 potential |
| 60594, 1×4×3 window frame | 44 | 26 pairs of 3010 → 3008, 18 of 3005 → 3004 | 80 studs in frame sockets, all potential. 80 sockets on frame studs, 69 confirmed and 11 potential |
| 24866, five-petal 1×1 plate | 2 | 2 pairs of 3020 → 3031 | 12 studs in petal sockets, all confirmed |
| 3062b, round hollow-stud 1×1 brick | 1 | 1 pair of 3024 → 3023b | 2 sockets on round-brick studs, both potential |

The proposal column is disjoint. The contact column includes later failures and every installed copy. Two baseplate-first proposals also touched petals. The members comprise **225 tile pairs, 46 brick pairs and five plate pairs**. Two proposals in `bench-70.ldr` each affect three installed benches. The other 274 affect one copy each.

### What the native matcher establishes

For ordinary stud/socket pairs, pyldraw3 1.7.0 checks feature compatibility, opposing axes within 2°, perpendicular centreline distance within 0.25 LDU, proximity to the receiving occurrence’s entry face, and positive projected depth. It selects a best socket per stud **per occurrence pair**. Nova’s adapter can expose an inscribed stud seat in a square socket with heuristic confidence. A native contact supplies an occurrence pair, two feature identities and frames, confidence, a contact grade and geometric residuals. Native matching alone does not establish exclusive occupancy across other occurrence pairs. The entry-face estimate uses bounds, and the reported penetration is a distance to the far bound, not a measured clutch depth. [Nova adapter](../../ldraw_tools/connection_adapter.py) · [Pinned environment](../../pyproject.toml)

| Additional production requirement | What the experiment found |
|---|---|
| Both moulds in the plain-parts list, both sites on their modelled grid, face and axis | Checking a changed plain member against its known body is an independent sanity check. Requiring a reviewed *rectangular peer body* prevents measuring a perfectly identifiable stationary site on a baseplate or window. This gate alone distinguishes none of the 250 stable interfaces from the 26 weaker ones. |
| Opposite kinds, co-located feature origins and exactly opposing axes to 0.0001 | Opposite stud/socket kind already follows from this native match. Whole-origin coincidence and this tight angular agreement are stronger. The offset control below shows how native matches can survive a measurable move. Retain the changed-member grid and registration checks in a first relaxation. |
| Complete member, replacement and neighbour metadata, unique occupied peer sites, reviewed square-seat provenance for potential contacts | These guard against missing, ambiguous or weak evidence. Completeness is relative to the metadata. Pair-local matching or an unchanged count cannot establish these properties. |
| Same external peer identity, feature ID and world position, no lost or gained sites, no confirmed-to-potential downgrade | These compare the two constructions, which the single-scene matcher cannot do. All 26 weaker Copper Bean proposals would pass a count-only test. |
| Shared immediate underside support within the installed section by the members’ step, followed by independent collision evaluation | These answer assembly and geometry questions beyond connector matching. Their effects are measured separately below. |

### Comparing the installed interfaces

For each installed copy, the experiment keyed a site by the unchanged peer occurrence, its feature ID and its world position. It compared both endpoints’ kinds, roles, world positions, axes, stated freedoms and confidence, the contact grade, and all six native residual fields. It checked coverage, competing claims on member and peer sites, and contacts between edited members or copies. It preserved the native distinction between confirmed and reviewed square-socket potential. The replacement can have a different mould-local feature ID or a different azimuth around a circular stud. The evidence file includes the full frames and feature sources for inspection. This comparison applies only to ordinary stud/socket contacts.

Across **280 installed pairs**, all **1,146** occupied external sites had the same stationary counterpart, endpoint positions and axes, and residuals after replacement. This includes 392 sites on listed peers and 754 on unlisted peers. Of the 1,146, **331** stayed confirmed, **607** stayed potential and **208** fell from confirmed to potential. In the 250 proposals with stable evidence, the source class, square-adapter flag and stated freedoms also stayed the same. In the other 26, eight sockets per proposal changed from primitive evidence at 1.0 to a rotating heuristic seat at 0.8. Stable evidence can therefore support connector equivalence even with a non-rectangular neighbour. Identical counts cannot establish it.

| Copper Bean example | Individual before/after evidence |
|---|---|
| **#166**, main MPD lines 18 + 20, colour 71, two 3070b → 3069b | One of two occupied studs on baseplate line 7 is `stug8@R8/stug-8x8@R0/stug-4x4@R0/stug-2x2@R1/stud@R2/studC` at (−310, 0, −250), axis −Y, shadow confidence 1.0. The socket on each construction is at that point, axis +Y, heuristic confidence 0.8. Socket IDs end in `L8:I0` and `L8:I1` respectively. The 90° roll changes the square tile’s mould frame. Both circular seats retain the same alignment, zero entry gap and potential grade. |
| **#1**, `bean-flat-one.ldr`, lines 1010 + 1012, colour 19, two 3010 → 3008 | All 16 sites remain occupied. The first block concerns a window, yet the eight downgraded sites are on supporting parts at lines 991 (seven) and 993 (one). For example, the stud on 3008 at line 991, (−130, −240, −10), axis −Y, still meets a +Y socket. The original socket has primitive confidence 1.0. Its replacement uses the heuristic at 0.8 and the contact becomes potential. Two window envelopes remain unresolved. |
| **#5**, same section, lines 1008 + 1028, colour 19, two 3005 → 3004 | Four occupied sites survive. On window line 954 the unchanged female `snap_cyl@L10:I3` is at (−150, −264, 10), +Y, heuristic 0.8. The original and replacement male shadows are at the same point, −Y, confidence 1.0. The grade stays potential and the frame envelope still requires review. |

**Independent collision result.** The 276 trials yielded 316 `review_oriented_bounds` witnesses touching replacements. Every witness involved a peer that already overlapped at least one original member, with the same classification and no increase over the larger original oriented penetration. Of these, 313 measured 4 LDU and three measured about 0.0431 LDU. This explains why many look like stud-zone contacts. An equal depth against one larger bounding box does not establish that the same volume or material is occupied. Nova can distinguish stud-zone and body overlap for profiled rectangular pairs. Here it lacks that clearance evidence. All 276 remain unassessed under every tested acceptance policy. The 11 pickup and six boombox cases with this same original diagnostic also have unresolved envelopes. [Collision classification](../../ldraw_tools/collision.py)

## Support policy experiment

The current rule recognizes immediate support on the members’ socket sides, using local orientations. A shared carrier is a witness that they already belong together. Distinct carriers, or foundations joined exclusively from above, may also belong to one assembly. Conversely, two things installed on the same display base can be intended to lift off separately.

Each alternative still requires all installed copies to pass the connector comparison, independent collision gate and authoring constraints. Each newly admitted pair must belong to one original component. With pair-local unchanged contacts, exact external site preservation and no interactions between edits, contracting such a pair preserves the partition of the remaining vertices. A path through the finished model is a much weaker claim about the builder’s intended construction unit.

The table gives **additional** suggestions relative to production. Three connector policies were crossed with every support policy. The first keeps both grids, the second waives only the unlisted-peer test, and the third uses the native before/after comparison without grid or absolute co-registration tests. They produced identical final candidate sets in every column. For the 276 connector-blocked pairs, the comparison alone left 250 eligible interfaces. Requiring shared support left 225, a local two-site path or shared support left 229, and a local single-site path or shared support left 241. The independent collision gate removed all of them.

| Model | Candidates | Current accepts | Common above | Two confirmed, plain | Two confirmed, any | Two sites, plain | Two sites, any | Single-site path | Global component |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Porch | 10 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Battlement | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| Market stall | 8 | 1 | 1 | 0 | 0 | 1 | 1 | 2 | 2 |
| Boarding stairs | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Pickup | 26 | 2 | 2 | 1 | 1 | 5 | 5 | 5 | 10 |
| Boombox | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 2 |
| Copper Bean | 429 | 130 | 0 | 0 | 8 | 0 | 8 | 18 | 18 |
| **All** | **489** | **139** | **3** | **1** | **9** | **6** | **14** | **28** | **33** |

- **Common above** admits a common same-owner peer on the members’ stud sides within their construction step horizon. A single seat per member can qualify.
- **Local path** restricts every vertex to a direct placement in the same *installed section* through the pair’s STEP. Shortest witness paths are recorded. The order of placements within one STEP is unconstrained. Each path edge uses ordinary co-centred, opposed stud/socket evidence with complete endpoint metadata and unique claims. The single-site variant allows one such seat, including a reviewed potential seat.
- **Two sites** requires two distinct parallel stud axes on *each edge*, separated laterally by at least 20 LDU. Two separated contacts constrain the single-stud rotational degree of freedom in the idealized fit. **Confirmed** requires both contacts to be confirmed. **Plain** restricts all vertices of the path to the admitted rigid, one-piece rectangular families. Other variants can traverse a baseplate or a part whose internal mechanism the graph does not describe. No version measures clutch, loads, flex or ease of disassembly.
- **Finished** repeats the local two-site test using every step. It gave the same 14 additions on this corpus. A controlled later-step bridge distinguishes these policies. **Global component** admits any path through the completed installation, including sibling sections and potential contacts. Its 33 additions are a permissive upper bound for these trials.

### What the visible changes mean

![Five Copper Bean proposals shown as original and replacement, with highlighted members, neighbouring envelopes and catalogue-colour views](design-lint-policy-copper.webp)

All **18** Copper Bean `no_shared_stud_support` proposals preserve their native sites, avoid collision vetoes and belong to one original component. Fourteen are in the main section, two in the roof, and two in the shop. None has a common same-owner top carrier by its build step. Eight have a local two-confirmed-site path. Every one of those eight runs **tile → 3034 plate → 3811 baseplate → 3034 plate → tile**. For **#392**, lines 423 + 429, the two 3068b tiles retain all eight confirmed sites on distinct 3034s as one 87079. The modelled connectivity is an excellent match. The longer tile changes the pavement pattern and ties the two underlying strips together. The witness is evidence of attachment through the display foundation, and says little about whether a paver joint was intentional. The other ten cases need at least one single-site edge. **#113**, roof lines 1632 + 1634, would replace two white tiles on different carriers. Its two potential sites agree, but a seam disappears from the roof cap.

The same distinction applies to connector-blocked cases. The grid of **#166** visibly changes even if the sockets can be verified. **#426**, green planting plates at lines 1886 + 1888, offers a more plausible hidden simplification. It preserves 23 measured sites, including contacts with the baseplate and flowers. Its four unresolved envelopes prevent a clearance conclusion. **#1** visibly removes a joint beneath windows and also loses connector confidence. These are separate reasons to hesitate.

![Market stall foundation, two pickup joints, battlement and porch shown before and after each hypothetical replacement](design-lint-policy-support.webp)

| Example | Assessment |
|---|---|
| **Pickup #24**, `pickup-chassis.ldr`, p0010 + p0011 | **Plausible improvement with demonstrated interface preservation.** Two black 3795 plates → 3032 retains 32 confirmed sites. A four-edge route through three 3034 plates stays inside the chassis and build step, with two confirmed seats per edge. The deck above hides the removed seam in the installed view. The proposal does not rely on the deck for its path. |
| **Pickup #2**, `pickup-body.ldr`, p0008 + p0009 | All 48 changed-member sites are confirmed. The internal support route uses reviewed potential contacts elsewhere. The orange deck joint is visible. Compare pickup **#1** immediately adjacent, which also preserves 48 confirmed sites but needs an excursion outside the body to justify the merge. Five extra pickup suggestions under global connectivity alone include cabin tiles for which the body supplies the connection. |
| **Market stall #1**, p0001 + p0002 | Two foundation plates have no carriers underneath. Their 12 occupied sites are all on top, eight confirmed and four potential. Different upper parts join the two halves along a 12-edge single-site path. A larger reddish-brown base looks plausible under the counter. Evidence of equivalent attachment is stronger than evidence about removal or assembly stiffness. Market **#2** has a common upper plate and a two-site path, with potential seats. |
| **Battlement #1**, p0011 + p0024, and **boombox #12/#13** | The battlement’s corner bricks meet on separate supports. A four-edge path containing single-site connections would justify merging them under the loose policy, with two potential contacts at the edited parts. The joint is visible in the masonry. The boombox pairs likewise retain two potential sites on the fascia. These may be deliberate surface divisions. |
| **Porch #4**, p0029 + p0033 | **Demonstrably changes the graph.** Eight before and eight after sites are confirmed, with matching endpoints and clear collision evidence. Full-scene recomputation shows that the larger tile links two previously independent groups. Every tested policy keeps this rejection. |

The cutaways show actual transformed part meshes with selected members drawn over surrounding geometry. The second view pair uses catalogue colours and normal occlusion. These views establish where a seam changes and how a part is situated. They cannot establish the designer’s intent, material clearance or part–colour availability, which remains unknown.

## Recommendation

1. **Split the connector diagnostic from the clearance decision.** For a stationary unlisted peer, compare its actual occupied stud/socket interface across the two trials. Retain absolute registration, the changed members’ grids, complete metadata, exclusive site claims, comparable freedoms and nondegrading confidence and grade. Return the peer path, site identity, poses and the specific difference. If the interface is equivalent and the independent collision envelope is unresolved, report both facts. This would give a more accurate explanation for 250 candidates without accepting an unverified clearance.
2. **Keep the immediate support shortcut and add a same-section, step-local two-confirmed-site path through plain parts as the first alternative.** This handles rigid foundation connections from above, multiple underlying carriers and sideways decks in their own local frames. It gives **140** corpus suggestions, including pickup #24. Emit the supporting path and occupied sites for every installed copy. A cohort of one warrants review before broadening that policy. Retain the pre-edit component guard, all installed-copy comparisons and the independent collision checks.
3. **Present weaker paths as evidence for manual review.** For example, show that #392’s support route runs through the display base. A generic connected-component test alone would offer 33 extra suggestions, including cross-section dependencies and visible detail courses. A path crossing a step, a removable module or a possible moving joint needs affirmative assembly information. A future study of the 316 envelopes would need separate local solid-clearance evidence around the actual mating features. Identical bounding depths are insufficient.

## Verification and reproduction

The study ran on `feature/design-lint` at `cc88ddbd` with the same official parts library, repository shadows and pyldraw3 1.7.0 as the performance evaluation. It called the optional linter with a budget of 100,000, reused the validated scene and indexed trials, and continued past the original early return **in the research harness only**. Eleven source-policy exclusions stayed excluded. The other 478 geometry trials include trials for existing accepts and rejections. All 489 original classifications, reasons, source placement identifiers/lines and replacements matched the saved production evaluation. SHA-256 of every source file matched its committed bytes before and after inspection. [Indexed evaluator and previous performance measurements](design-lint-performance.md)

For an independent check, the harness recomputed native contacts and collisions over the whole hypothetical scene on every geometry trial in the first five models, two boombox trials and nine Copper Bean trials. The Copper Bean sample includes a grade loss, a mixed-direction window interface, a roof, a round brick, baseplate and petal contacts, a multiple-carrier walkway and both triple-use bench edits. All **51** sampled trials agreed on the complete ordered incident contact records and collision witnesses. The harness also compared the partition of surviving neighbours from the locally updated graph with the full graph and recorded whether the original partition survived. All 429 Copper Bean pairs received the indexed experiment. The Copper Bean research run took 111.1 s including the nine full-scene checks, evidence extraction and support-path experiments. The earlier unmodified production benchmark took 21.58 s for the same 429 candidates. These timings cover different work.

The [controlled fixtures](../../bench/design_lint_policy_controls.py) use two 3023b plates with a 3003 brick above. Upright and after rotating the nested assembly 90° about Z, the shared-underside test fails, the local confirmed path succeeds and four sites are preserved. Moving the bridge to the next STEP leaves only finished/global support evidence. Removing it leaves two independent parts and zero contacts on both sides, so the component guard matters even when the external site map is empty. A separate plate trial deliberately offsets an otherwise valid replacement by 0.1 LDU. All four native contacts retain their peer IDs. The occupied positions and residuals change, which the comparison detects. The 20 existing design-lint unit tests also passed.

With Nova’s configured Python and LDraw library, run from the repository root. The optional oracle accepts the addresses stored in the ledger, or `all`. A full reference replay of every Copper Bean edit is substantially slower.

```sh
export OPENBLAS_NUM_THREADS=1
python -m bench.design_lint_policy_controls
python -m bench.design_lint_policy examples/copper-bean/copper-bean.mpd \
  --oracle '2/21+22,2/20+30,4/66+67,1/132+134,5+6,206+209,199/0+1,202/0+1,202/2+3' > /tmp/copper-policy.json
```

The [compressed JSON ledger](design-lint-policy-evidence.json.gz) contains all seven input paths and hashes. Under each model, `occurrences` maps integer IDs to installed paths, reference, source section, line, step and pose. Each candidate contains the original decision, source placements, replacement transform and answers for all 27 connector/support combinations. Each studied copy contains both endpoint records per occupied site and the actual support routes. Collision vetoes include corresponding original witnesses. For example, extract Copper Bean #392 and its per-copy routes with the following command.

```sh
gzip -dc bench/design-lint/design-lint-policy-evidence.json.gz |
  jq '.models[] | select(.input | endswith("copper-bean.mpd")) | .candidates[] | select(.number == 392)'
```
