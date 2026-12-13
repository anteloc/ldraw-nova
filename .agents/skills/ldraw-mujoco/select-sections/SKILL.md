---
name: select-sections
description: 'Instance IDs and section selection: zero-based type-1 placement paths such as `0/46/1`, `root`, `ldraw-mujoco inspect` (a JSON inventory of placed parts and submodels with IDs, parents and source lines), and `--section SECTION[:ID]` to check one submodel instance or a union of instances, with the ambiguity and name/ID mismatch rules. Use when checking only part of a large model, when a report names IDs you need to locate, or when a repeated submodel must be selected by `section:id`.'
---

# Select sections and find IDs

Check only part of a model, such as one module of a large ldraw-nova build, and
find what an ID in a report refers to. `inspect` lists every placed part and
submodel instance; `--section` selects instances for `check` and
`interference`.

## IDs

IDs are **zero-based type-1 placement indices through the full input tree**,
joined with `/`. For the 106-1 sample, `0` is the car, `0/46` one wheel
assembly and `0/46/1` its tyre.

- Identical parts at different placements have different IDs.
- Comments, STEP lines and geometric primitives do not count as placements.
- `root` names the input model itself; a standalone DAT has one physical
  occurrence, `0`.
- IDs stay unchanged when you select subsets.
- IDs identify occurrences in one source revision, not permanent identities:
  editing or regrouping placements can change them. Keep the source/dependency
  hashes from the inventory alongside IDs.
- Inline faces in an LDR assembly become one in-memory part per section, with an
  ID ending in `inline` (e.g. `0/inline`) and no source line. Edit their parent
  placement instead.

## List IDs: inspect

```sh
bin/ldraw-mujoco inspect data/models-annotated/106-1.mpd
```

It prints a JSON inventory of all placed parts and submodels: IDs, parent IDs,
references, source sections and lines, and source-file hashes. It needs the
source model and its external submodel files, but no parts library or mesh
compilation. Unplaced definitions appear in `available_sections` without an ID.
Run these from ldraw-nova's root; `data/models-annotated/106-1.mpd` stands in for your own `output/TASK/ai-NAME.mpd`.

## Select instances: --section

Use `--section SECTION[:ID]` to select an instance and its descendants:

- A subsection name is accepted only when it has **one placed instance**.
- Repeated subsections require **`section:id`**, even when the repetitions
  come from repeated ancestors. An ambiguous name lists complete selectors.
- Repeat `--section` to include several instances, including different submodels.
- Selecting a parent and its child includes each occurrence only once.
- An unplaced definition cannot be selected; no standalone copy is invented.
- Bare IDs are rejected, and part IDs cannot be used as submodel selectors.
- Names are case-insensitive, and a qualified name must match its instance.

```sh
# One uniquely named car instance, including its child submodels.
bin/ldraw-mujoco check data/models-annotated/106-1.mpd --section "106 - car.ldr"

# One specific wheel and the uniquely named minifigure.
bin/ldraw-mujoco check data/models-annotated/106-1.mpd \
  --section "106 - wheel assembly.ldr:0/46" --section "106 - Minifig.ldr"
```

Selecting `106 - wheel assembly.ldr` by name is ambiguous: its IDs are `0/19`,
`0/46`, `0/47`, `0/48` and `0/49`. Use, for example,
`"106 - wheel assembly.ldr:0/46"`. The minifigure is
`"106 - Minifig.ldr:1"`, not `"106 - Minifig.ldr:0/46"`.

In ldraw-nova models, a module placed twice (for example a mirrored wing)
needs `section:id`; `inspect` gives the IDs.

## What a selection keeps

- All selected geometry keeps its composed source placement and inherited
  colors; one shared vertical offset puts the lowest selected point on the
  ground.
- Only selected parts are meshed and attach to each other, so a selected
  module's parts that rest on unselected ones may show up as floating or fall.
- The full assembly namespace is still indexed: missing external submodel files
  block the check even when they are not selected.

In Python, pass `sections=[...]` to `import_ldraw`, `check`, `interference` or
`support` (see [python-api](../python-api/SKILL.md)).

## Source docs

Verbatim copies, for details not covered above:

- [README.md](references/README.md)
