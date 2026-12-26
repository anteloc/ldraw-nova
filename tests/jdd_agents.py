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


def test_modelling_rules_are_mandatory():
    assert_meaning(
        section(AGENTS, 'Working in ldraw-nova', 'Modelling rules (MANDATORY)'),
        Noul(instructions='Does the document require SNOT and advanced techniques unless the user asks for something else, directly or indirectly?'),
        Noul(instructions='Does the document say that a plan for a new model always includes a LEGO design made with x2cad before the build?'),
        Noul(instructions='Does the document say to ask the user whether to make a design when a model is started without a plan?'),
        Noul(instructions='Does the document say to ask about a design whenever the user gives a photo, even in the middle of the work?'),
        Noul(instructions='Does the document say to show the user drafts of the design until the user approves it?'),
        Noul(instructions='Does the document say to deliver drafts quickly instead of perfecting them?'),
        Noul(instructions='Does the document allow collisions and floating parts in a design, and say to fix at once only what is obvious and quick to fix?'),
        Noul(instructions='Does the document say that the finished model may differ from its design?'),
        Noul(instructions='Does the document require schematics drawn from the finished model as a deliverable?'),
    )


def test_design_card_explains_how_to_draw_a_lego_design():
    assert_meaning(
        (Path(__file__).parents[1] / 'docs/agent/cards/design.md').read_text(),
        Noul(instructions='Does the document say to draw the design with real LEGO parts?'),
        Noul(instructions='Does the document give the command that draws the design?'),
        Noul(instructions='Does the document say to stop, show the draft and wait for the user?'),
        Noul(instructions='Does the document say what to do with a photo?'),
        Noul(instructions='Does the document tell the builder to correct the mistakes of the design while building?'),
    )
