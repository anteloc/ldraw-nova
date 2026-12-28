# Maintaining ldraw-nova

This page is for changing the toolkit or the knowledge base. Agents that build models start at [AGENTS.md](../../AGENTS.md).

## Measure changes to what agents produce

A change to tools, documents or lessons is accepted on [benchmark](../../bench/README.md) results, not on passing tests alone. Run the baseline before the change and the same suite after it; revert changes that do not move their target metric beyond the noise of the repeats. `bench/reading_cost.py` measures the reading the entry document requires; keep it under 6,000 tokens.

## Change the tooling

Work in `ldraw_tools/` with the related tests in `tests/`:

```sh
.venv/bin/python -m pytest tests/test_<area>.py -q
.venv/bin/python -m pytest -q                  # broad changes; about 2 minutes
.venv/bin/python -m pytest -q -m exhaustive    # after changing connector data or pyldraw3; about 4 minutes
```

Up to six test files run side by side, so a test must not depend on another file or write to a shared path; `-n 0` runs them one after another. The `exhaustive` tests compare generated data with a full recalculation; the normal run leaves them out.

Keep the suite small, at most 410 tests:

- Write one test per rule, not one per item. Loop over the items with `subtests`, so that a failure names the item.
- Add a test for a defect that happened or could plausibly happen. If an existing test already runs those lines, extend it.
- Mark a test `exhaustive` when it takes longer than about 10 seconds to recheck generated data.

`./setup.sh` installs test dependencies, including LSynth for flex tests. Keep CLI help, the [cards](../agent/cards/) and the `docs/agent/` references aligned with behaviour. After changing arguments, regenerate the command reference (`tests/test_cli_reference.py` fails while it is stale):

```sh
.venv/bin/python scripts/cli_reference.py
```

The card examples are built by `tests/test_cards.py`, and `tests/test_knowledge_ranking.py` holds golden queries that must keep an acceptable answer in the top three. `build` and `review` print summaries (`ldraw_tools/report.py`); complete reports go to `--report` files and review bundles. `tests/jdd_*.py` check what a document means with Jev; run them with `.venv/bin/jdd` (network, `TYPESAFE_API_KEY`) after changing AGENTS.md. Regenerate the SNOT interface table after connector or library changes:

```sh
.venv/bin/python scripts/snot_interfaces.py
```

Model generation is validated by its own review artifacts and the benchmark, not by rerunning the software test suite.

### Parts shelf

`search parts` ranks parts by `ldraw_tools/data/parts-shelf.json`: what the official sets use and how those parts connect there. After a library, shadow, `connection_adapter.py` or `placement.py` change, regenerate it and its pictures (about two minutes); `pytest -m exhaustive tests/test_parts_shelf.py` fails while it is stale:

```sh
.venv/bin/python scripts/parts_shelf.py          # shelf, reserve and kits; --gaps lists used parts that lack connector data
.venv/bin/python scripts/parts_shelf_board.py    # docs/agent/reference/parts-shelf.md
```

### Advanced techniques

`examples/techniques` holds the models of [brick.camp](https://github.com/brickcamp/site), each with a page that search opens. Edit the pages by hand. `scripts/techniques.py` made them and says how to import a newer version of the site. The examples count as correct: check the larger model that uses one, not the example. `tests/test_techniques.py` checks the pages and `tests/jdd_techniques.py` the [guide](../agent/guides/advanced-techniques.md).

### Technic techniques

`examples/technic-techniques` holds mechanisms, one page per need: so far the linkages of [lego-linkages](https://github.com/kovzol/lego-linkages) (GPL-3.0, [licence](../../examples/technic-techniques/LICENSE)). Builders copy the plan section on the page, not the model. Edit the pages by hand and keep three things the same: the section on the page, the first section of `plan.json` and the parts of `model.mpd`. After a change to `model.mpd`, update `model_sha256` and `parts_digest` in the page. `tests/test_techniques.py` checks all of this and builds every pose of the page's table.

To add a technique, write the entries **Used for**, **Choose it when** and **Leave it when** with sources, replace friction pins (`2780`, `6558`) by frictionless ones (`3673`, `32556b`) at every joint that turns, and check each pose with `bin/ldraw-mujoco interference`. Do not run the hold check on a linkage alone: it is made to move, and only the model around it holds it.

### Technic data

The Technic tables are generated from the installed library, its LDCad shadow data and the official sets in `data/models-annotated`. After a library or shadow update, or a change to the port rules in `ldraw_tools/technic_ports.py`, regenerate them in this order:

```sh
.venv/bin/python scripts/technic_ports.py                 # derived ports -> ldraw_tools/data/technic-ports.json
.venv/bin/python scripts/technic_corpus.py ports --apply  # seat rates in official sets; records usage and withheld ports
.venv/bin/python scripts/technic_ports.py                 # applies the withheld ports
.venv/bin/python scripts/technic_gears.py                 # gear facts and mesh geometries -> technic-gears.json
.venv/bin/python scripts/technic_parts_reference.py       # docs/agent/reference/technic-parts.md
```

`ldraw_tools/data/technic-parts.json` holds the hand-reviewed parts. The scripts never regenerate it, and it overrides derived ports. `tests/test_technic_ports.py` fails when the derived table is stale or no longer reproduces every reviewed port.

Before you add a Technic check or change a threshold, measure it on the official sets:

```sh
.venv/bin/python scripts/technic_corpus.py checks
```

An error must fire less than once per 1,000 official placements; anything noisier ships as a warning. The command writes its rates and examples to `bench/technic-corpus.json`; [the November 2026 record](../../bench/2026-11-technic.md) explains those rates and the causes fixed so far. The mutation test in `tests/test_technic_checks.py` and the Walker1 cross-check in `tests/test_mechanism_crosscheck.py` must keep passing. The cross-check reads `../LegoTechnicSimulation` and skips when that checkout is absent.

### Schematics

`ldraw_tools/data/schematics/*.py` are the sheets that `schematics` starts every model with. They are ordinary x2cad scripts with three placeholders; `_model.py`, copied beside them, fills their title blocks and marks the misplaced parts, which it finds by their number in the final review. `ldraw_tools/deliver.py` fills in the work time and the buildability, exports them as PNG and PDF, makes the other files the user gets and prints the results card. `tests/test_schematics.py` checks that the sheets draw, `tests/test_deliver.py` checks the files and the card, and `tests/jdd_schematics.py` checks what the documents say about them.

### Buildability

`ldraw_tools/buildability.py` counts the parts that are not placed correctly, from the reports of `ldraw-mujoco` and its own search for parts that no building order puts together. That search must raise no false alarm. In December 2026 it flagged no part in 42 official sets (13,886 parts) and 48 AI models (68,514 parts), and all nine parts of the ring in `tests/test_mujoco_review.py`, which passes every other check.

`ldraw_tools/building_order.py` writes the building steps when `finalize` runs, and `check_steps` in `buildability.py` follows them again in the final review. Four rules hold them together:

- **Submodels are not judged on stability.** They may fall apart depending on how they are held, and 28 of 80 official sets have submodels in loose pieces. Only what is in the way counts there; only the whole model must stay joined, and gravity is left to the hold check.
- **Only proof counts as in the way:** studs, pins, axles, and square bricks, plates and tiles. Bounding boxes of other parts only make the tool prefer another order.
- **Bad steps are a warning.** In December 2026 the check flagged 2.4 of every 1,000 parts in 139 official sets (33,684 parts), where people use the play between parts or bend a hose.

- **A step shows all its parts.** A flat part with half of its face under others of the same step moves to a step of its own. 94% of the steps in 124 official sets have no such part. A step looks ahead for parts that go with it, so that layers fill up instead of alternating.

After a change, run `finalize` on copies of finished models. In December 2026 all 49 of them (86,508 parts) came out with the same parts in the same places, no blocked part and at most 10 things in a step, and a second run changed nothing. Flat parts hidden in their step went from 6,527 to 5.

### Design lint

`ldraw_tools/design_lint.py` uses a fast contact path only for the pinned pyldraw3; after a dependency change, `tests/test_design_lint_differential.py` must still match the full-scene reference on its six repository models. The [design plan](../../bench/design-lint/design-linter.md), evaluation reports and the evidence read by `bench/design_lint*.py` live in `bench/design-lint/`.

## Learn from output/

`output/` is the agents' work directory: one folder per task with plans, generators, `metrics.md` timings, review bundles, notes and, when `LDRAW_AGENT_TRACE` is set, a JSONL trace of every CLI call. It is the source for forensics: which lessons and references agents actually used, how they used them, what worked and what failed. It is never an example source; agents are told not to search it (they may study one model there, when the brief [names it as the starting point](../agent/guides/change-models.md)), and nothing in `ldraw_tools` indexes it. Promote a construction from `output/` only through a package registration with its own review (for aircraft, the atlas `--install` gates).

## Change the knowledge base

Package READMEs own `ldraw-knowledge` registrations. Edit those owners and regenerate compatibility catalogs with each atlas README's command. Keep scopes, aliases, source attribution and source, BOM and visual freshness gates. `data/` and `lsynth-examples/` hold source research, not admitted construction lessons. The 2026 plans and reports were removed on 2026-12-13; read them from git history: `git log --diff-filter=D --name-only -- docs/plans docs/reports`.

Lessons are most useful as recipes: a small plan that `review` builds, using `on` and `orient` placements an agent can copy, plus one paragraph on when to use it. A lesson made only of a finished MPD and prose forces the agent to re-derive coordinates.

## Visual evidence for admitted lessons

New or changed geometry needs matching visual evidence before admission. Inspect every retained or improved model and submodel, both isolated and in its actual parent placement, with `bin/ldraw-xray` ([xray workflow](../agent/guides/xray.md)); text and JSON alone are insufficient. Reuse existing images only when their source hashes and selections match. Record skipped coverage: automatic contacts stop above 500 placements, a section review excludes parent and sibling interactions, and BOM agreement, connectivity, rendered poses and material clearance are distinct evidence. None alone proves strength or motion. For annotation, read the [annotator workflow](../agent/guides/annotate-models.md) and use `bin/ldraw-annotator` with the supplied database read-only.
