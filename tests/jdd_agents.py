"""What AGENTS.md must tell a building agent. Run with `.venv/bin/jdd` (network and TYPESAFE_API_KEY)."""
from pathlib import Path

from jdd import assert_meaning, section
from typesafe_sdk import Noul

AGENTS = (Path(__file__).parents[1] / 'AGENTS.md').read_text()


def test_says_which_way_a_model_faces():
    assert_meaning(
        section(AGENTS, 'Working in ldraw-nova', 'LDraw facts'),
        Noul(instructions='Does the document say that the front of a model faces -Z?'),
        Noul(instructions='Does the document say which side the front view shows?'),
    )


def test_says_how_to_find_parts():
    assert_meaning(
        section(AGENTS, 'Working in ldraw-nova', 'Commands'),
        Noul(instructions='Does the document say that a part can be searched by what it does, such as side studs?'),
        Noul(instructions='Does the document say that search results marked shelf are the parts to choose first?'),
    )
