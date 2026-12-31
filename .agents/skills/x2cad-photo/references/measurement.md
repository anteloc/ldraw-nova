# Measured drawing

For one view with real sizes, from one photo and a few known sizes, such as those of a data sheet. `calibrate` finds where the camera was from a few points whose real position you know. Then every outline comes in real millimeters, without perspective, with smooth lines and sharp corners.

**Never work out coordinates or sizes in your head.** Write what you know in the script, run it, and read the numbers that it prints. Run it early, with the marks and two or three parts. A run takes seconds, and drawing again does not trace again.

1. **Get the original photo**, not a thumbnail, taken as squarely from the side as possible. Do not crop it. Read the published sizes: length, width without mirrors, height, wheelbase and tire sizes.
2. **Look at the grid** once for the whole photo, then enlarged at each end, at the roof, and where each tire touches the ground. Two to four parts fit in one enlargement.
3. **Copy the script below.** Replace the sizes, the pixels and the parts by those of your photo.
4. **Run it, read the summary, and look at `NAME-photo.png`.** The yellow crosses are your marks, and the circles are where the camera sees them.
5. **Fix** what the warnings and the picture show, and add the rest of the parts. Stop when there are no warnings and the lines follow the photo to a few pixels.

```python
from pathlib import Path

from x2cad import Plot
from x2cad import drafting as d
from x2cad import photo as p

# From the data sheet, in mm
LENGTH, WIDTH, HEIGHT, WHEELBASE = 4284, 1789, 1456, 2636
RIM = 17 * 12.7 + 20  # Radii, for a 225/45 R17 tire. The rim shows about 20 mm more.
TIRE = 17 * 12.7 + 225 * 0.45

# x = 0 at the left hub, y = 0 on the ground. The car faces right.
car = p.Photo(Path(__file__).with_name("side.jpg"))
at = car.calibrate(
    {   # name: (pixel, (x, y, depth)), with None for what you do not know
        "rear-hub": (car.center((655, 1110, 1000, 1455)), (0, None, 0)),
        "front-hub": (car.center((2700, 1122, 3045, 1467)), (WHEELBASE, None, 0)),
        "rear-ground": ((828, 1527), (0, 0, 0)),
        "front-ground": ((2869, 1539), (WHEELBASE, 0, 0)),
        "roof": ((1736, 454), (None, HEIGHT, WIDTH / 2)),
    },
    ends=((396, 1064), (3344, 1089)),
    size=(LENGTH, WIDTH, HEIGHT),
)
left, right = at["left"][0], at["right"][0]

# Parts. First what lies in front of others.
car.trace("mirror", (2222, 708, 2388, 846), depth=-60)
car.outline("body", (390, 450, 3350, 1545), keep=(0, 0, 3600, 1400))  # Without the tires
car.outline("headlamp", (3068, 941, 3330, 1065))
car.outline("tail-lamp", (420, 796, 532, 932))
car.trace("windows", (760, 495, 2345, 811))
car.trace("front-door", (1585, 814, 2415, 1318))
car.trace("rear-door", (938, 803, 1597, 1305), include=[(1270, 1050)])
car.trace("handle", (1640, 884, 1789, 926))
car.trace("rear-bumper", (392, 1019, 640, 1320))
car.line("rear-arch", [(533, 1333), (563, 1124), (687, 993), (827, 955), (967, 994), (1091, 1127), (1122, 1336)])
car.line("front-arch", [(2577, 1345), (2611, 1136), (2737, 1005), (2877, 967), (3017, 1007), (3139, 1139), (3166, 1348)])

plot = Plot(420, 297)
d.pens(plot, 0.5)
sheet = d.sheet(plot)
side = d.View(plot, (150, 130), 1 / 20)  # Where (0, 0) is on the sheet, and the scale.
plot.pen(side.thick)
car.draw(side)

plot.comment("Wheels", id="wheels")
for x in (0, WHEELBASE):
    plot.pen(side.thick)
    plot.circle(side(x, TIRE), side.length(TIRE))
    plot.circle(side(x, TIRE), side.length(RIM))
    side.center_mark((x, TIRE), TIRE)

plot.comment("Ground line", id="ground")
plot.pen(side.thick)
plot.line(side(left - 300, 0), side(right + 300, 0))

plot.comment("Dimensions", id="dimensions")
side.linear((left, 0), (0, 0), -12, text="({})")  # Parentheses for what is measured on the photo.
side.linear((0, 0), (WHEELBASE, 0), -12)
side.linear((WHEELBASE, 0), (right, 0), -12, text="({})")
side.linear((left, 0), (right, 0), -21)
side.linear((left, 0), (at["roof"][0], HEIGHT), -14, axis="y")
side.title((62, 215), "SIDE VIEW, RIGHT")
d.title_block(
    plot,
    sheet.frame,
    "FIVE-DOOR HATCHBACK",
    {"DRAWING": "HB-SIDE", "SCALE": side.ratio, "UNITS": "MM", "SHEET": "1 / 1"},
    subtitle="SIDE ELEVATION",
)
```

`draw` prints the camera and the size of every part, for your dimensions and to check them:

```
camera 5.2 m away; marks miss by 4 pixels at most
  front-door           x   1015 to  2190   y   312 to  1008   1175 x 696 mm
```

## Marks and parts

- **The ends** are the outermost pixels of the body, at any height. Leave out tow hooks, plates, exhausts and aerials.
- **The roof mark** is the highest pixel of the roof, not of an aerial, a rack or roof rails, unless the published height includes them.
- **The ground marks** are where the tires touch the ground, straight below the hubs.
- **The hub marks** come from `center`, with a box around the rim. Do not use the badge in the middle, which lies deeper.
- **A car that faces left** has its front hub at `(0, None, 0)`, and its rear hub at `(WHEELBASE, None, 0)`. x always grows to the right.
- **Depth:** most parts need none. `trace` and `line` put them on the side of a usual car, which curves away at its ends and leans in towards the roof, and `outline`, or `line` with `depth="edge"`, puts them on its edge. Only mirrors stick out: `depth=-60`.
- **Box panels, not gaps:** the whole door, not the line around it. If SAM finds only the gap, add an `include` point in the middle of the panel.
- **Use `line` for black on black**, such as wheel arches, and for lines that are not the edge of a panel. 5 to 9 pixels are enough.
- **An edge that two parts share is drawn once.** You do not need to remove it.
- **Usual parts of a side view:** body, windows, doors, handles, arches, bumpers, sill, lamps, fuel flap, mirror and wing. Draw tires and rims as circles, from the tire size.

| Problem | Fix |
| --- | --- |
| `mark 'roof' is 25 pixels off` | Look at that mark on an enlarged grid. Then check its size on the data sheet. The mark with the largest miss is usually the wrong one. |
| `the marks put the camera ... but the data in the photo says` | An end is wrong, often a tow hook or a plate, or the photo was cropped |
| `the marks do not tell how far away the camera was` | Give `ends` and `size`. For something that is not a car, add a mark at another depth. |
| `'headlamp' and 'body' share an edge on the photo, but` | Trace both with `outline`, or draw both with `line(..., depth="edge")` |
| `Numbers still missing` | Add marks. The five above and the ends are enough. |
| A corner of the outline is cut or bulges | Leave it if it is less than 1% of the car. The larger the box, the coarser the outline. Otherwise trace that corner as a part of its own, such as the bumper. |

**For something that is not a car**, leave out `ends` and `size`, give marks at two depths or more, and give each part its `depth`.

**Accuracy:** lengths on the side are good to about 25 mm, and overhangs to about 50 mm.
