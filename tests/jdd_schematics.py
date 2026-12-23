"""What the documents must say about schematics. Run with `.venv/bin/jdd` (network and TYPESAFE_API_KEY)."""
from pathlib import Path

from jdd import assert_meaning, section
from typesafe_sdk import Noul

ROOT = Path(__file__).parents[1]
AGENTS = (ROOT / 'AGENTS.md').read_text()
REVIEW = (ROOT / 'docs/agent/cards/review.md').read_text()
CHANGE = ROOT / 'docs/agent/guides/change-models.md'


def test_schematics_are_a_deliverable():
    assert_meaning(
        section(AGENTS, 'Working in ldraw-nova', 'Mandatory model deliverables'),
        Noul(instructions='Does the document list schematics of the finished model among the mandatory deliverables?'),
        Noul(instructions='Does the document say that both the scripts that draw the schematics and their images are delivered?'),
    )


def test_review_card_says_when_and_how_to_draw_them():
    assert_meaning(
        section(REVIEW, 'Review card', 'Deliver'),
        Noul(instructions='Does the document give the command that draws the schematics of a model?'),
        Noul(instructions='Does the document say to draw the schematics from the finalized model?'),
        Noul(instructions='Does the document tell the agent to open the schematics images before delivery?'),
    )


def test_an_earlier_model_is_a_starting_point_only_when_the_brief_names_it():
    assert_meaning(
        section(AGENTS, 'Working in ldraw-nova', 'Build a model'),
        Noul(instructions='Does the document forbid taking examples from the output/ folder?'),
        Noul(instructions='Does the document make an exception for an existing model that the brief names as the one to improve or vary?'),
    )


def test_guide_explains_how_to_change_a_model():
    assert_meaning(
        CHANGE.read_text() if CHANGE.exists() else '',
        Noul(instructions='Does the document explain how to get schematics of a model that has none?'),
        Noul(instructions='Does the document say to leave the folder of the original model unchanged?'),
        Noul(instructions='Does the document explain how to try a change on a drawing before building it?'),
        Noul(instructions='Does the document say that a turn in x2cad has the opposite sign of a yaw in a plan?'),
        Noul(instructions='Does the document explain how to reuse a submodel when only the finished MPD file is available?'),
        Noul(instructions='Does the document explain how to compare the drawings before and after the change?'),
        Noul(instructions='Does the document say to keep crediting the authors of the original model?'),
    )
