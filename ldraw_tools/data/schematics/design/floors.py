"""The floor plans and the section of design.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _sheet import sheet
from design import CREDIT, PALETTE, PANELS, TITLE

plot = sheet(TITLE, "FLOORS", {name: p for name, p in PANELS.items() if p.cut is not None}, PALETTE, credit=CREDIT)
