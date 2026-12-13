---
name: fix-defects
description: 'The check-and-fix loop for a generated model: run `ldraw-mujoco check`, read the failed stage and the ranked `fixes` in check.json (`move` seats a misaligned cluster, `drop` lowers a floating one, `push` clears a clash), find the placement each hint names by its source line and `0 //` comment, apply `move_ldu` in that line''s own coordinates (or to a repeated submodel''s placement, `placed_at`), rebuild and check again until every stage passes. Covers `--all`, `--output-dir`, `--tolerance`, `--seconds`, `move_world_ldu`, `seats`/`seat_on`, `instances` and the worked gear-drive example. Use when `check` failed and you need to turn its report into edits of an ldraw-nova plan or MPD.'
---

# Fix the defects check reports

Turn a failed `ldraw-mujoco check` into edits of the model's source, then
check again until every stage passes. The root skill covers install, the
libraries and the stages.

## The loop

1. Build the model (for ldraw-nova: `./ldraw-agent build PLAN --output output/TASK/ai-NAME.mpd`).
2. Check it:

   ```sh
   bin/ldraw-mujoco check output/TASK/ai-NAME.mpd \
     --library data/ldraw --shadow data/offLibShadow --output-dir output/TASK/check
   ```

3. Read the summary it prints: the stage that failed, the worst pairs and
   clusters, and up to 15 `fixes`, likeliest cause first. The complete report
   is `check.json` in the output directory.
4. Apply the **first** fixes, starting with `move` hints: seating a misaligned
   cluster also clears the clashes it causes.
5. Rebuild and check again. When interference and support pass, hold gets its
   turn and may name falling parts.
6. Stop when it prints `passed` and exits with 0.

Then render the parts you moved (for example with ldraw-xray, highlighting
their lines) and run the model's normal review again.

## Read a fix

```text
gear-drive.mpd failed at interference. Wrote output/gear-drive/check
  interference: 2 interpenetrating pairs
     2.07 LDU  line 22 base: 6 x 6 base  x  line 25 rail_-24_-40: 1 x 6 rail bonded across both bearing towers
     2.07 LDU  line 22 base: 6 x 6 base  x  line 27 rail_-24_40: 1 x 6 rail bonded across both bearing towers
  support: 2 clusters (1 main, 1 misaligned)
  fixes (1, likeliest first):
    move line 22 base: 6 x 6 base (frame.ldr) by [0, 0, 10] LDU (placed at lines 8): seats 12 on line 25
```

This is the ldraw-nova gear drive from ldraw-mujoco's `tests/data/`. Its base
sits half a stud off the rails' stud rows; moving it 10 LDU seats 12 studs and
clears both clashes. The same hint in `check.json`:

```json
{
  "action": "move",
  "edit": {"id": "0/0", "section": "frame.ldr", "line": 22,
           "comment": "base: 6 x 6 base", "reference": "3958.dat"},
  "move_ldu": [0, 0, 10],
  "size": 1,
  "instances": 1,
  "placed_at": [8],
  "seats": 12,
  "seat_on": {"id": "0/1", "section": "frame.ldr", "line": 25,
              "comment": "rail_-24_-40: 1 x 6 rail bonded across both bearing towers",
              "reference": "3009.dat"}
}
```

| Field | Meaning |
|---|---|
| `action` | `move` seats a misaligned cluster; `drop` lowers a floating cluster; `push` clears a remaining clash |
| `edit` | the line to edit: `id`, `section`, `line`, `comment` (the `0 //` line above it), `reference` |
| `move_ldu` | the change to that line's position, in the line's own coordinates: its section's frame, which may be turned or mirrored per instance |
| `size` | parts in the cluster that moves (move, drop) |
| `seats`, `seat_on` | move: how many of its studs or sockets then mate, and with which line |
| `drop_ldu`, `onto` | drop: how far it would fall, and the part it would land on (`null`: the ground) |
| `depth_ldu` | push: the clash depth |
| `instances`, `placed_at` | identical hints merged from the instances of a repeated submodel, and those instances' placement lines |

The support stage's cluster also carries `move_world_ldu`, the same move in the
world frame.

Order of the hints: moves first, then drops for floating clusters, then one push
per remaining clashing line, on the part in the most pairs.

## Turn a hint into an ldraw-nova plan edit

ldraw-nova writes `0 // <placement id>: <note>` above every part line, so the
text before the colon in `edit.comment` is the placement to change (here
`base`). `edit.section` is the plan section that holds it.

- **`at` placement:** add `move_ldu` to its `at`; both are in the section's
  coordinates.
- **Relative placement** (`on`, `under`, `join`, `attach`, `snap`): the part
  follows its support, so change what decides its position (`offset_studs` on
  an `on` placement is in the support's axes, in studs of 20 LDU; another stud,
  socket or hole), or move the support it hangs from. After rebuilding, the
  named line must have moved by `move_ldu`.
- **A whole submodel instance moves:** the hint names its placement line in the
  parent section; move that module placement.
- **Generated plans:** make the repair in `generate.py`, so a rebuild keeps it.

Edit the MPD itself only when there is no plan, and then edit the named line's
position in its section.

## Repeated submodels

Identical hints from several instances of one submodel merge into one hint:
`instances` counts them and `placed_at` lists their placement lines. Fix the
line inside the submodel once. When one line needs different moves in
different instances, the placements, not the line, are off: fix the
`placed_at` lines instead.

## Options

| Option | Default | Use |
|---|---|---|
| `--library LIBRARY` | `LDRAW_DIR`; required | parts library the model was built with |
| `--shadow SHADOW` | `LDCAD_SHADOW_LIB`; required | repeat for several shadow sources |
| `--no-shadow` | | check without connector metadata: far fewer parts attach |
| `--section SECTION[:ID]` | whole model | check selected submodel instances (see [select-sections](../select-sections/SKILL.md)) |
| `--tolerance TOLERANCE` | 0.5 | LDU of overlap treated as CAD rounding |
| `--seconds SECONDS` | 5 | how long the model must hold |
| `--solver {newton,cg,pgs}` | newton | `cg` for thousands of touching parts that do not attach |
| `--all` | off | run every stage after a failure too |
| `--output-dir OUTPUT_DIR` | `output/INPUT_STEM/check` | where `check.json` (and, once hold ran, `scene.xml`, `import.json`) go |

## check.json

| Key | Holds |
|---|---|
| `passed`, `failed_stage` | the verdict and the first failing stage (`interference`, `support`, `hold` or `null`) |
| `fixes` | the ranked hints above |
| `stages.interference` | pairs and lines (see [find-clashes](../find-clashes/SKILL.md)) |
| `stages.support` | clusters and statuses (see [support-and-hold](../support-and-hold/SKILL.md)) |
| `stages.hold` | present once hold ran: `holds`, `moved_bodies`, `moved_parts` |

## Pitfalls

- `unmatched_connectors` on a cluster counts connectors that coincide but did
  not mate: a connector-matching gap in the tool, not a reason to move the part.
- `loose` and `grounded` clusters do not fail support; hold decides whether a
  loose one stays put.
- Fix one misplaced part before chasing the clashes and falls it causes: a
  part off its studs makes everything above it fall.
- Reports cite line numbers of the file you checked. After any edit, rebuild
  and check again rather than reusing old line numbers.
- IDs belong to one source revision: editing or regrouping placements can
  change them.

## Source docs

Verbatim copies, for details not covered above:

- [README.md](references/README.md)
