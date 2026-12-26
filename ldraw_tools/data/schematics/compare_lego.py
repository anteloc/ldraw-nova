"""AI-TITLE: the initial design on the left, the end result on the right, to one scale.

The design is a draft: each difference should be a decision, not an accident. Redraw: ./ldraw-agent schematics PATH/ai-NAME.mpd
"""
import sys
from pathlib import Path

from _model import legend, mark, misplaced, title_block
from x2cad import Plot, bricks as b, drafting as d

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "../design"))
from design import build as design

built = b.model(HERE / "../ai-NAME.mpd")
wrong = misplaced(HERE / "../ai-NAME.mpd", built)
LOOKS = {"front": "FRONT", "left": "FROM THE LEFT"}

plot = Plot(420, 297)
d.pens(plot, 0.18)
sheet = d.sheet(plot)


def scale(places):
    """The largest scale at which both looks of both models fit in these places."""
    return min(b.fit(plot, d.Frame(*place), parts, look).scale for look, place in zip(LOOKS, places) for parts in (design, built))


# The two looks under each other or, for a tall model, beside each other: places on the left half of the sheet.
places = max(([(30, 168, 175, 88), (30, 64, 175, 88)], [(30, 64, 84, 192), (121, 64, 84, 192)]), key=scale)
for heading, parts, right in ("INITIAL DESIGN", design, 0), ("END RESULT", built, 195):
    plot.comment(heading)
    plot.text((30 + right, 272), heading, size=6)
    for (look, name), (x, y, width, height) in zip(LOOKS.items(), places):
        plot.comment(f"{heading}, {name}")
        view = b.fit(plot, d.Frame(x + right, y, width, height), parts, look, scale=scale(places))
        view.draw(parts, fill=True)
        if parts is built:
            mark(view, wrong)
        view.title((x + right, y + height + 3), name)
plot.pen(d.THIN)
plot.line((215, 62), (215, 280))

legend(plot, wrong)
title_block(plot, sheet, "DESIGN AGAINST BUILD", built, "AI-TITLE", "AI-CREDIT", COMPARES="DESIGN VS END RESULT", DESIGNED=f"{len(design)} PARTS")
