"""AI-TITLE: each view of the initial design, and the same view of the end result.

The design is a draft: each difference should be a decision, not an accident. Redraw: ./ldraw-agent schematics PATH/ai-NAME.mpd
"""
import sys
from pathlib import Path

from _model import facts, legend, mark, misplaced
from x2cad import bricks as b

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "../design"))
from _sheet import sheet
from design import PALETTE, PANELS

CUTS = False  # True: the floor plans and sections
panels = {name: panel for name, panel in PANELS.items() if (panel.cut is not None) == CUTS and not name.startswith("DETAIL")}
build = b.model(HERE / "../ai-NAME.mpd")
wrong = misplaced(HERE / "../ai-NAME.mpd", build)
plot = sheet("AI-TITLE", "DESIGN AGAINST BUILD", panels, PALETTE, credit="AI-CREDIT", model=build, notes=facts(build),
             mark=lambda view, cut: mark(view, wrong, cut))
legend(plot, wrong)
