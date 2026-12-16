"""The Jev questions asked about every chunk. This file IS the hypothesis under test.

Jev answers one snap judgment per question, so "signal-to-noise" is never asked directly. Instead
we ask about its signs, and `lucix.jev` combines the answers in code:

- signal:  `density` (how much is concrete information)
- noise:   `noise_share` (how much adds nothing) and one presence check per noise type
           (`has_filler`, `has_repetition`, `has_off_topic`, `has_boilerplate`)
- value:   `importance` (is this information worth an agent's context at all), a separate axis
- baseline `usefulness`: the whole judgment as one question, kept only to test whether the
           decomposition beats it (theory T3 in REPORT.md)

Questions point at the parts of the state built by `Chunk.state()`: `document`, `section`, `chunk`.
Scores describe situations, not degrees, because Jev judges each level on its own.
"""

from typesafe_sdk import Noul, NoulCriteria, Score

# Intrinsic mode: no task known. One request per chunk asks all of these at once.
INTRINSIC = {
    "density": Score(
        instructions=(
            "How much of `chunk` is concrete information, such as names, dates, numbers, events, "
            "definitions, rules or steps, rather than words that add nothing?"
        ),
        criteria=[
            "Almost nothing concrete; it is filler, boilerplate or repetition",
            "Some concrete facts, but most of the text adds nothing",
            "Mostly concrete facts, with some sentences that add nothing",
            "Nearly every sentence states a distinct, concrete fact",
        ],
    ),
    "noise_share": Score(
        instructions=(
            "How much of `chunk` tells the reader nothing about `section` of `document`, "
            "because it is filler, repeated statements, unrelated text or boilerplate?"
        ),
        criteria=[
            "None; every sentence carries information about the section",
            "A little; one or two sentences add nothing",
            "A lot; a large part of the text adds nothing",
            "Most; the information is buried in noise",
        ],
    ),
    "importance": Score(
        instructions=(
            "How important is the information in `chunk` to someone who needs to understand "
            "the subject of `document`?"
        ),
        criteria=[
            "Trivia or a peripheral detail most readers would skip",
            "Supporting detail that adds color or completeness",
            "Significant information a good summary would mention",
            "Essential; core facts about the subject",
        ],
    ),
    "has_filler": Noul(
        instructions="Does `chunk` contain sentences that state no information at all?",
        criteria=NoulCriteria(
            true=(
                "Padding, generic remarks, empty transitions or pleasantries that could be "
                "deleted without losing any fact"
            ),
            false="Every sentence states something specific",
        ),
    ),
    "has_repetition": Noul(
        instructions="Does `chunk` state the same information more than once?",
        criteria=NoulCriteria(
            true="A fact or sentence appears again, word for word or reworded",
            false="Each fact appears once",
        ),
    ),
    "has_off_topic": Noul(
        instructions="Does `chunk` contain sentences about something unrelated to `document` and `section`?",
        criteria=NoulCriteria(
            true="Some sentences are about a different subject altogether",
            false="Every sentence relates to the subject of the section",
        ),
    ),
    "has_boilerplate": Noul(
        instructions="Does `chunk` contain boilerplate or artifacts instead of content?",
        criteria=NoulCriteria(
            true=(
                "Licence or legal text, navigation or menu text, citation markers, edit links, "
                "cookie notices or leftover markup"
            ),
            false="Only the section's own content",
        ),
    ),
    # Holistic baseline, not used in any composite.
    "usefulness": Score(
        instructions="How useful would `chunk` be as context for an AI agent working on tasks about `document`?",
        criteria=[
            "Useless; it would only waste the agent's context",
            "Mostly noise, with a little useful content",
            "Useful, but with noticeable noise",
            "Highly useful; every part earns its place",
        ],
    ),
}


def needed_question(task: str) -> Noul:
    """Does `chunk` state information an agent needs for `task`? The question the tool asks (lucix.distill):
    the best of the three task questions in E2 and E5."""
    return Noul(
        instructions={
            "question": "Does `chunk` state information an agent needs to complete this task?",
            "task": task,
        },
    )


def task_questions(task_id: str, task: str) -> dict:
    """Task-conditioned mode: how much of `chunk` an agent needs for `task`.

    Keys are `{task_id}.{question}`, so the questions for many tasks fit in one request per chunk.
    The task goes in a structured `instructions` object, apart from the question itself.
    """
    return {
        f"{task_id}.needed": needed_question(task),
        f"{task_id}.on_subject": Noul(  # the RAG-passages cookbook's relevance check
            instructions={"question": "Does `chunk` address the subject of this task?", "task": task},
        ),
        f"{task_id}.relevant_share": Score(
            instructions={"question": "How much of `chunk` is relevant to this task?", "task": task},
            criteria=["None of it", "A sentence or two", "About half", "Most of it", "All of it"],
        ),
    }
