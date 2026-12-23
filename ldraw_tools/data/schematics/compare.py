"""AI-TITLE: the design in magenta over the built model.

The design is a draft: each difference should be a decision, not an accident. Redraw: ./ldraw-agent schematics PATH/ai-NAME.mpd
"""
import sys
from pathlib import Path

from x2cad import bricks as b

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "../design"))
from _sheet import sheet
from design import PALETTE, PANELS

CUTS = False  # True: the floor plans and sections
panels = {name: panel for name, panel in PANELS.items() if (panel.cut is not None) == CUTS and not name.startswith("DETAIL")}
plot = sheet("AI-TITLE", "COMPARE", panels, PALETTE, credit="AI-CREDIT", model=b.model(HERE / "../ai-NAME.mpd"))
