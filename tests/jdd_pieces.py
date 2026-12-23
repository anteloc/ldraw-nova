"""What examples/pieces/README.md must tell a building agent. Run with `.venv/bin/jdd`."""
from pathlib import Path

from jdd import assert_meaning
from typesafe_sdk import Noul

GUIDE = (Path(__file__).parents[1] / 'examples/pieces/README.md').read_text()


def test_a_builder_can_use_a_piece():
    assert_meaning(
        GUIDE,
        Noul(instructions='Does the document show how to include a piece file in a plan?'),
        Noul(instructions='Does the document explain how to turn a position in studs and bricks into the at coordinates of a piece?'),
        Noul(instructions='Does the document give the size of the hole that each piece needs in the wall?'),
        Noul(instructions='Does the document say how a piece gets the colour of the wall?'),
        Noul(instructions='Does the document say what must lie on top of a piece to hold it?'),
        Noul(instructions='Does the document say how to make the right end of the cornice from the left end?'),
    )
