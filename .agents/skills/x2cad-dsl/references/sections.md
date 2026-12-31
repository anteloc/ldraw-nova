# Sections of a drawing

Each `plot.comment(...)` starts a section, which runs to the next comment. Every section has an id:

- `id="fe-lamps"` gives an explicit id, written as `{#fe-lamps}` at the end of the comment. It survives moves, edits and new titles. Use short ids such as `view-part` for the sections you will iterate on, and grep the script for the id to find a section's code.
- Without `id`, the id is a slug of the comment, as for Markdown headings: `Front elevation: lamps` becomes `front-elevation-lamps`. It survives moves and edits of the commands, but not a new title.
- Ids must be unique in a plot, so `plot.comment` raises an error on a repeated id or comment. Pass a distinct `id=`.

A selection `-s SECTION` is a section id, a 1-based index or part of a title, ignoring case, and can repeat. For example, `-s "Front elevation"` selects every section of that view.

```sh
uv run x2cad sections list name.hgl                    # id, line, bytes, pens and ink bounds of each section
uv run x2cad sections show name.hgl -s fe-lamps         # the section's HPGL
uv run x2cad sections render name.hgl -s fe-lamps -o lamps.png             # over the faded page
uv run x2cad sections render name.hgl -s fe-lamps --isolate --dpi 300 -o lamps.png  # alone, cropped
```

- **Find the part to fix.** Compare a region of the grid preview with the ink bounds in `sections list`. Then render the section to confirm that it is the one that draws there.
- **Check what a fix touched.** When `draw` overwrites an earlier `.hgl`, it prints the sections that differ. A status is one of these:
  - `changed`: the commands differ.
  - `added` or `removed`.
  - `moved`: the section is in a new place in the order.
  - `affected`: the commands are the same, but the section draws differently because it relies on a pen or fill style set by a changed section.

  If a section changed that you did not mean to change, undo that edit. To fix an `affected` section, select its pen and fill style at its start, so that it stands alone.

  ```text
  sections: 1 changed, 34 unchanged
    changed  fe-lamps  Front elevation: headlamps, indicators, bumper, windscreen, mirror
  ```
- **Edit the HPGL directly.** Do this for raw HPGL or for parallel work on separate parts:
  1. `sections extract FILE -s SECTION -o part.hgl` writes the selection with the state it needs. Every other section becomes a stub that draws nothing. Render it and fix it on its own.
  2. `sections replace FILE part.hgl [-o OUT]` puts back the sections you edited, matched by id. Stubs and unchanged sections are ignored.
  3. `sections diff OLD NEW` compares two files the same way `draw` does.

  For a file drawn from a script, fix the script instead, because `draw` overwrites the `.hgl`.
- **Pin the ids of a raw file.** `sections stamp FILE` writes every implicit id into its comment, so that the ids survive new titles.
- **Limit.** A section that starts with a relative move depends on where the previous section left the pen. `Plot` sections always start with an absolute move.
