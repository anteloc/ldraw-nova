"""What the advanced techniques guide must tell a building agent. Run with `.venv/bin/jdd` (network and TYPESAFE_API_KEY)."""
from pathlib import Path

from jdd import assert_meaning
from typesafe_sdk import Noul

GUIDE = (Path(__file__).parents[1] / 'docs/agent/guides/advanced-techniques.md').read_text()


def test_says_when_to_use_a_technique():
    assert_meaning(
        GUIDE,
        Noul(instructions='Does the document say for which needs an agent should look for a technique, such as angled walls or round towers?'),
        Noul(instructions='Does the document say how to search for a technique and how to read its page?'),
    )


def test_says_how_to_mount_a_technique():
    assert_meaning(
        GUIDE,
        Noul(instructions="Does the document say how a plan places a technique's section onto a stud of the model?"),
        Noul(instructions='Does the document say what to do when the page asks to keep an area around the stud clear?'),
        Noul(instructions="Does the document say how to change a technique's colours?"),
    )


def test_says_what_to_do_when_a_check_fails():
    assert_meaning(
        GUIDE,
        Noul(instructions='Does the document say what to do when ldraw-mujoco reports overlapping parts inside a technique?'),
        Noul(instructions='Does the document say that the checks count for the whole model, not for a technique alone?'),
    )
