# Design card

A new model is first drawn as an ordinary CAD drawing, in studs, bricks and LDU but without parts, and then built from it.

```sh
./ldraw-agent schematics output/TASK/design            # add --floors for a building
```

This writes `design.py`, a worked example, and draws it. Replace the example, rerun and open every image.

## Architect

- **Proportions first.** Look up the real length, width and height, choose one scale, and derive every main size from them in the script.
- **Draw what makes the subject recognizable:** the outline as real curves, and each feature with its position, size, colour and depth. Add views until nothing is left to guess; call enlarged ones `DETAIL …`. Walls and openings stand on whole studs; trim may use steps of ½ stud and 1 plate (⅓ brick).
- **Buildings: rooms first.** Rooms and furniture set the floor plans; walls and floors around them set the outside. Each door and window is one entry, so floor plan and facade agree. At figure scale:

  | Item | Size |
  |---|---|
  | Wall | 1 stud |
  | Storey | 8⅔ bricks clear + 2 plates of floor |
  | Door | 4 studs wide, 6 bricks high |
  | Window | 2, 4 or 6 studs wide |
  | Stairs | 3–4 studs wide, about 1 stud forward per brick up, free floor at both ends |
  | Free floor to walk | 2 studs |

- **Mechanisms:** draw shafts (`axis`), gear pitch circles, strokes and both end positions (`phantom`). Tabulate ratios and strokes. Put shafts and holes on the 20 LDU grid: `Panel(..., unit=STUD)`, `box(..., unit=STUD)`.
- **Check** that the views agree, labels are readable, and doors, stairs and moving parts have room.
- **Stop and show the images for approval,** unless told not to ask.

## Builder

- **The design is a draft, not a template.** It was drawn without parts, so not everything will fit. Build the same thing, with its proportions, features, rooms and character, as close as real parts allow and better where they allow more. Do not copy it line by line.
- **Correct its mistakes as you go:** things that collide, cannot be reached, cannot be built or look dull. Choose what keeps the intention, carry on and note it.
- Read `design.py`: its positions are the plan's coordinates, so use the same origin.
- `./ldraw-agent schematics output/TASK/ai-NAME.mpd` also draws `compare.png`, the design in magenta over your model. Look early, once the main volumes stand. Each difference should be your decision, not an accident.
- Report what you changed, and why.
