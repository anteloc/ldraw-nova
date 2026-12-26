# Design card

A design is a set of LEGO schematics: real parts, drawn with x2cad before the build. The user sees draft after draft until they approve one. The [modelling rules](../../../AGENTS.md#modelling-rules-mandatory) say when to make one.

## Architect: draw a draft, show it, refine it

```sh
./ldraw-agent schematics output/TASK/design
```

This writes `design.py`, a short example, and draws it. Replace the example with your subject, rerun and open the image. The [x2cad-bricks skill](../../../.agents/skills/x2cad-bricks/SKILL.md) has every call, common parts and recipes. Find other parts with `./ldraw-agent search parts`. Where an x2cad skill says `uv run x2cad`, use `bin/x2cad`.

- **Be quick.** Settle the scale and the main sizes, draw, and judge the rest on the picture. Do not overthink it: the user looks at every draft and says what to change. Keep the script about as short as the example.
- **Proportions first.** Look up the real length, width and height, choose one scale, and derive the main sizes from them.
- **Only what makes the subject recognizable:** its outline and its few main features, in the right place and colour. Leave small parts and trim to the build.
- **SNOT and [advanced techniques](../guides/advanced-techniques.md)** already belong in the draft, where they shape the subject. Read that guide before you draw the first draft, in a command of its own. `up="front"` turns a part's studs to the front.
- **Imperfect is fine.** Collisions, floating parts and weak joints are solved in the build. Fix only what is very obvious and very quick to fix, such as a door above its floor, and do that at once.
- **Buildings: rooms first.** Rooms and stairs set the floor plans, and the walls around them the outside. Add a floor plan with `view.section`. At figure scale:

  | Item | Size |
  |---|---|
  | Wall | 1 stud |
  | Storey | 8⅔ bricks clear + 2 plates of floor |
  | Door | 4 studs wide, 6 bricks high |
  | Window | 2, 4 or 6 studs wide |
  | Stairs | 3–4 studs wide, about 1 stud forward per brick up, free floor at both ends |
  | Free floor to walk | 2 studs |

- **Mechanisms:** a section along the main shaft, and gears with `view.pitch_circle`. Shafts and holes stand on the 20 LDU grid.
- **Stop and show the image,** with the choices you want confirmed in a sentence or two. Redraw it with what the user asks for, show it again, and repeat until they approve it. Go on without asking only if told to.

## From a photo

The user decides whether a photo gets a design: ask for each one, also when it arrives in the middle of the build. For a photo that only adds details, draw just those, in a script of their own beside `design.py`; the same command draws it.

Usually it is enough to look at the photo and estimate its proportions. When measurements matter, use the [x2cad-photo skill](../../../.agents/skills/x2cad-photo/SKILL.md), or [x2cad-survey](../../../.agents/skills/x2cad-survey/SKILL.md) for several photos of one thing. They need x2cad's large `photo` extra. If it is missing, say so and draw by eye.

## Builder

- **The design is a draft, not a template.** Build the same thing, with its proportions, features, rooms and character, as close as real joints allow and better where they allow more. Do not copy it line by line.
- **Correct its mistakes as you go:** things that collide, float, cannot be reached, cannot be built or look dull. Choose what keeps the intention, carry on and note it. The finished model need not match the design.
- Read `design.py`: its positions are the plan's coordinates, so use the same origin. Turns are opposite: `turn=90` in x2cad is `"yaw": -90` in the plan.
- `./ldraw-agent schematics output/TASK/ai-NAME.mpd` also draws `compare.png`, the initial design and your model side by side at the same scale. Look early, once the main volumes stand. Each difference should be your decision, not an accident.
- Report what you changed, and why. The [final schematics](review.md#schematics) are drawn from the finished model, not from the design.
