---
name: reference
description: Reference for every ./ldraw-agent command and output contract, the LDraw format, and connector evidence and snapping. Use when looking up a command's options, an output file's contract, an LDraw record or transform rule, or how connectors are discovered and snapped.
---

# ldraw-nova reference

Look-up material for the toolkit: every command and flag, what each command writes and returns, the LDraw file format, and how connector evidence and snapping work. Task skills link here instead of repeating these details; the workflow itself is in the root [ldraw-nova](../SKILL.md) skill.

## Which reference to open

| You need | Open |
|---|---|
| a command's flags and defaults | [commands](commands/SKILL.md) |
| what a command writes, reuses or replaces; exit codes; review bundle contents | [cli-contracts](cli-contracts/SKILL.md) |
| an LDraw line record, matrix, colour code, MPD or BFC rule, or a spec page | [ldraw-format](ldraw-format/SKILL.md) |
| connector IDs, `connectors`/`snap`, collision result meanings, measured wheel packs | [connectors-and-snapping](connectors-and-snapping/SKILL.md) |

## Conventions shared by every command

- Run from the repository root. Global options (`--library`, `--shadow`, `--no-shadow`) go **before** the command name.
- Reports are JSON. Exit 0 = the selected checks passed; 1 = a check failed; 2 = bad input, dependency or execution failure. Read `diagnostics`, coverage and `physical_validity` (always `not_proven`), not just the exit code.
- `--report FILE` saves the complete report; `--quiet` prints one line; `--full` prints everything.
- `--section NAME` scopes to a FILE block and its dependencies (indices become section-local); `--colour CODE` resolves inherited colour for it.
- Never read library `.dat` files: `part`, `search parts` and `dimensions` answer part questions.

## Subskills

Read the one that matches your task:

- [commands](commands/SKILL.md): Every ./ldraw-agent command with its options, generated from the argument parser: core commands (flex, review, examples, knowledge, technic, vehicle, doctor, search, dimensions, part, colours, finalize, build, validate, render) and specialist commands (discover, spaceship, manual, mechanism, catalog, design, part-board, index, spec, sections, study, extract, matrix, profiles, inspect, bom, compare-bom, snap, connectors, cad-check, glb). Use when looking up a command's flags and defaults.
- [cli-contracts](cli-contracts/SKILL.md): CLI and output contracts: setup, review artifacts and failure behaviour, construction manuals (manual prepare and export), reviewed real-set submodels, mechanism studies, discovery and inspection (Technic structures, System vehicles), Jev part discovery, studying and extracting complex references, generating from a plan, individual checks and exports, the automation contract (JSON output, exit codes), category discovery and visual design, and retrieving or registering construction knowledge. Use when a command's output files, exit codes or side effects matter.
- [ldraw-format](ldraw-format/SKILL.md): LDraw records, transforms and specification sources: line types 0-5, the transform matrix and coordinates, colours, MPD structure, BFC and other metadata, dimensions and origins, with page references into the LDraw specification. Use when reading or writing LDraw lines by hand, checking a rotation matrix, or answering a format question.
- [connectors-and-snapping](connectors-and-snapping/SKILL.md): Connector evidence and snapping: configuration and coverage of LDCad shadow connectors, discovering and previewing connections, applying snaps to an MPD copy, interpreting collisions, pyldraw3 compatibility notes, and measured wheel assemblies. Use when running connectors or snap, or when a connection is missing or unexpected.
