# Design card

A new model is first sketched and shown, then detailed only as far as needed, and then built. Both drawings are ordinary CAD, in studs, bricks and LDU but without parts.

## Architect: sketch first

```sh
./ldraw-agent schematics output/TASK/design            # add --floors for a building
```

This writes `design.py`, a short example on one sheet, and draws it. Replace the example, rerun and open the image.

- **Draw early.** Settle only the scale and the main sizes before the first drawing, and judge the rest on the picture. Keep the script about as short as the example.
- **Proportions first.** Look up the real length, width and height, choose one scale, and derive every main size from them in the script.
- **Only what makes the subject recognizable:** the outline as real curves, and its few main features as plain shapes in the right place and colour. Leave out small parts, trim, enlarged views and tables.
- **Buildings: rooms first.** Rooms and stairs are plain boxes that set the floor plans; walls and floors around them set the outside. Draw doors and windows only on the sides that give the building its character, and no furniture. At figure scale:

  | Item | Size |
  |---|---|
  | Wall | 1 stud |
  | Storey | 8⅔ bricks clear + 2 plates of floor |
  | Door | 4 studs wide, 6 bricks high |
  | Window | 2, 4 or 6 studs wide |
  | Stairs | 3–4 studs wide, about 1 stud forward per brick up, free floor at both ends |
  | Free floor to walk | 2 studs |

- **Mechanisms:** shafts (`axis`), gear pitch circles and strokes. Put shafts and holes on the 20 LDU grid: `Panel(..., unit=STUD)`, `box(..., unit=STUD)`.
- **Stop and show the image,** with the choices you want confirmed in a sentence or two. Correct the sketch until the user agrees. Go on without asking only if told to.

## Architect: details after approval

If the sketch already says enough, hand it to the Builder as it is. Otherwise add to the same `design.py` what the Builder cannot decide alone, and nothing else:

- **Features** with a position, size, colour or depth that matters. Call enlarged views `DETAIL …`. Walls and openings stand on whole studs; trim may use steps of ½ stud and 1 plate (⅓ brick).
- **Buildings:** every door and window as one entry, so that floor plan and facade agree, a section through the stairs, and the furniture that needs room. The [detailed shop](../../../ldraw_tools/data/schematics/design/building_details.py) shows how.
- **Mechanisms:** both end positions (`phantom`), and a table of ratios and strokes.

Then rerun the command with `--details`. It adds the feature table and, with `--floors`, a sheet for the floor plans and sections; leave those out of the sheet in `design.py`, as the last line of the shop does. Check that the views agree, labels are readable, and doors, stairs and moving parts have room. Show the images if the details change what was agreed.

## Builder

- **The design is a draft, not a template.** It was drawn without parts, so not everything will fit. Build the same thing, with its proportions, features, rooms and character, as close as real parts allow and better where they allow more. Do not copy it line by line.
- **Correct its mistakes as you go:** things that collide, cannot be reached, cannot be built or look dull. Choose what keeps the intention, carry on and note it.
- Read `design.py`: its positions are the plan's coordinates, so use the same origin.
- `./ldraw-agent schematics output/TASK/ai-NAME.mpd` also draws `compare.png`, the design in magenta over your model. Look early, once the main volumes stand. Each difference should be your decision, not an accident.
- Report what you changed, and why.
