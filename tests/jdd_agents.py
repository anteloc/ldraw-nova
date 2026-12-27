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


def test_says_how_to_read_a_guide():
    assert_meaning(
        section(AGENTS, 'Working in ldraw-nova', 'Guides for specific subjects'),
        Noul(instructions='Does the document say to print only one guide or section per command?'),
        Noul(instructions='Does the document say that long output gets cut?'),
        Noul(instructions='Does the document give a command that prints a single section of a guide?'),
        Noul(instructions='Does the document name a section to read for buildings?'),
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


def test_rules_for_talking_to_the_user():
    assert_meaning(
        section(AGENTS, 'Working in ldraw-nova', 'Talk to the user (MANDATORY)'),
        Noul(instructions='Does the document say that delivering the model matters more than anything else?'),
        Noul(instructions='Does the document tell the agent to write a one-line message in plain English before each step?'),
        Noul(instructions='Does the document say that the description of a tool call does not replace a message to the user?'),
        Noul(instructions='Does the document say to announce a long step beforehand, with roughly how long it takes?'),
        Noul(instructions='Does the document say to show pictures of the work in progress in the chat?'),
        Noul(instructions='Does the document say to paste the tell_user line of every review into the chat?'),
        Noul(instructions='Does the document say to keep x2cad pictures out of the chat, except design drafts that the user has to approve?'),
        Noul(instructions='Does the document say to end with the results card exactly as the deliver command prints it?'),
    )


def test_deliverables_are_an_exact_list():
    assert_meaning(
        section(AGENTS, 'Working in ldraw-nova', 'Mandatory model deliverables'),
        Noul(instructions='Does the document give the command that makes the deliverables?'),
        Noul(instructions='Does the document list the LDraw model file, a GLB file, schematics, metrics and a Rebrickable parts list?'),
        Noul(instructions='Does the document say that the metrics show how many parts are not placed correctly?'),
        Noul(instructions='Does the document say to give the user nothing more than the listed files unless they ask?'),
        Noul(instructions='Does the document say to make the building manual only when the user asks for it?'),
        Noul(instructions='Does the document say that the final views and xray boards are for the agent to inspect and are not delivered?'),
    )


def test_review_card_explains_delivery():
    assert_meaning(
        section((Path(__file__).parents[1] / 'docs/agent/cards/review.md').read_text(), 'Review card', 'Deliver'),
        Noul(instructions='Does the document say in which order to run finalize, the final review, schematics and deliver?'),
        Noul(instructions='Does the document say that metrics.md must be written before the deliver command runs?'),
        Noul(instructions='Does the document show the two lines for work time and waiting time that metrics.md needs?'),
        Noul(instructions='Does the document say what to do when the deliver command reports a problem?'),
        Noul(instructions='Does the document say to read the clock at the very first action, and before and after each wait for the user?'),
        Noul(instructions='Does the document say that planning counts as work time?'),
    )
    assert_meaning(
        section((Path(__file__).parents[1] / 'docs/agent/cards/review.md').read_text(), 'Review card', 'Deliver', 'Buildability'),
        Noul(instructions='Does the document define when a part counts as not placed correctly?'),
        Noul(instructions='Does the document say that a model can pass the other checks and still have no order in which it can be built?'),
        Noul(instructions='Does the document say where the user sees the number of parts that are not placed correctly?'),
        Noul(instructions='Does the document say in which colour the schematics show misplaced parts?'),
        Noul(instructions='Does the document say that the deliver command writes these numbers, so that the agent must not write them?'),
        Noul(instructions='Does the document say what the buildability number does not cover?'),
    )


def test_review_card_explains_the_building_steps():
    assert_meaning(
        section((Path(__file__).parents[1] / 'docs/agent/cards/review.md').read_text(), 'Review card', 'Deliver', 'Building steps'),
        Noul(instructions='Does the document say that the finalize command puts the building steps in order by itself?'),
        Noul(instructions='Does the document say how many parts or submodels one step adds at most?'),
        Noul(instructions='Does the document say that a new step starts where a plate or tile would hide another one of the same step?'),
        Noul(instructions='Does the document say that finalize may move parts out of a submodel?'),
        Noul(instructions='Does the document say that no part changes its position or colour?'),
        Noul(instructions='Does the document say what to do when finalize names parts to remove or replace?'),
        Noul(instructions='Does the document say that a submodel may be in loose pieces until the model around it holds it?'),
        Noul(instructions='Does the document say that stability is only judged for the whole model?'),
    )


def test_design_card_explains_how_to_draw_a_lego_design():
    assert_meaning(
        (Path(__file__).parents[1] / 'docs/agent/cards/design.md').read_text(),
        Noul(instructions='Does the document say to draw the design with real LEGO parts?'),
        Noul(instructions='Does the document give the command that draws the design?'),
        Noul(instructions='Does the document say to read the advanced techniques guide before drawing the first draft?'),
        Noul(instructions='Does the document say to stop, show the draft and wait for the user?'),
        Noul(instructions='Does the document say what to do with a photo?'),
        Noul(instructions='Does the document tell the builder to correct the mistakes of the design while building?'),
    )
