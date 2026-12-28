# Advanced techniques

Use this guide when the brief needs something the stud grid does not give: an angled wall, a round tower, a ring, a ball, studs that change direction, a shift smaller than a stud or a patterned surface. The catalogue has 257 small models from [brick.camp](https://brick.camp). Each shows one technique as a section that a plan can place.

## Find one

```mermaid
flowchart LR
  N{What is missing?}
  N -->|a wall or panel at an angle| angles
  N -->|a round tower, ring, polygon or wheel| rings
  N -->|a ball, cube or other closed body| solids
  N -->|studs facing sideways, down or both ways| directions
  N -->|a shift smaller than a stud or plate| offsets
  N -->|a pattern on a wall, floor or roof| surfaces
  N -->|parts that slide, turn or lock| mechanisms
```

| Family | These pass every check as drawn | Words to search for |
|---|---|---|
| angles | 0112 wall at 36.9° on whole studs, 0224 panel at 60°, 0106 odd angles, 0255 tilt of 6° | angled wall, tilted panel |
| rings | 0057 round column, 0244 eight-sided column, 0033 hexagon, 0250 ring with spokes, 0120 rigid octagon | round tower, hexagon, wheel |
| solids | 0108 ball, 0010 cube with studs on five sides, 0258 hollow cube | sphere, dome, cube |
| directions | 0145 studs up and down, 0004 sideways and back, 0181 flip over a tile, 0029 upright plate | upside down, sideways |
| offsets | 0140 half a stud, 0127 one plate, 0185 4 LDU, 0165 3 LDU | half stud, half plate |
| surfaces | 0246 lap siding, 0116 herringbone, 0114 shingles, 0113 diagonal tiles | brick wall, cobblestones |
| mechanisms | 0195 slider between rails, 0036 clip on a bar, 0042 brick on an axle | sliding, turning |

For a movement (a straight line, a level lift, a walking leg) [choose a linkage](technic.md#choose-a-linkage).

```sh
./ldraw-agent knowledge search 'round tower' --family technique
./ldraw-agent knowledge show technique-0057
```

`show` prints the page: how it works, its numbers, how to mount and adapt it, and its sections with the seat of each. Open its picture too. `part CODE` names techniques that rely on a part.

## Place it

Copy *Place it* from the page and set `to` and `stud`:

```json
"assets": ["../../examples/techniques/0057-sixteen-sided-column/model.mpd"],

{"id": "tower", "ref": "0057 - layer-stack.ldr", "colour": 15, "recolour": {"25": 15, "14": 15, "4": 15},
 "on": {"to": "riser", "stud": 0, "socket_at": [-10, 40, 170]}, "purpose": "core of the tower"}
```

- **Keep the foot clear.** When the page gives an area to keep free of other studs, tile that area, or stand the section on the 1 x 1 round plate it names (85861; `ldraw-mujoco` finds no joint on the stud of 6141).
- **Colours:** `recolour` turns each old colour into yours; the page lists them. `mirror` makes the opposite hand.
- **Build on it:** name a part inside by its line, counted from 0, such as `"on": {"to": "tower/@69"}`. Reports use the same names.
- **Other size or shape:** follow *Adapt*, or rebuild it in your plan from *Numbers* and *Key parts*.
- Skip sections with the role `aid` or `exploded view`. Author and licence stay in the built file.

## When a check reports it

Take the technique itself as correct and do not check it alone: many hold only inside a larger build. The checks count for your whole model. Run `review PLAN --mujoco` on that and repair what it names:

| It reports | Do this |
|---|---|
| Overlap between the technique and its support | Clear the foot or add the round plate, as above |
| Overlap between parts inside the technique | Rebuild that piece in your plan from the page's numbers and change the part that overlaps |
| `misaligned` parts | The checker only knows joints on normal stud positions. Move those parts there, or take another technique of the family |
| Parts that move or tip in the hold | Add a second support: let a skin stand on tiles, or tie the top with a plate |

Read the page's *Care* line before you place a technique: it holds the warnings known so far.
