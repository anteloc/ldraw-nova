"""The feature table: every named shape of design.py with its position."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _sheet import feature_table
from design import CREDIT, PALETTE, PANELS, TITLE

plot = feature_table(TITLE, PANELS, PALETTE, credit=CREDIT)
