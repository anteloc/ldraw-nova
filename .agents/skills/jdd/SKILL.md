---
name: jdd
description: >
  Write and run JDD (Jev Driven Docs) tests: pytest tests that check what a
  document or one of its sections means, judged by TypeSafe's Jev, and that the
  expected sections exist. It is TDD for docs: state what the document should
  mean, watch the test fail, then write until it passes. Use whenever you
  create or change documentation (README, guide, API docs, AGENTS.md, SKILL.md)
  in a project that depends on `jdd` or has `jdd_*.py` files, and when the user
  mentions JDD, doc tests, or checking that a document says what it should.
---

# JDD: TDD for documentation

A code test compares expected and actual values. A doc test compares expected
and actual **meaning**: it sends the document to Jev with yes/no questions, and
passes or fails on the probability of yes that comes back.

## Write a doc test

Name the file `jdd_<document>.py` and put it with the project's other tests:

```python
from pathlib import Path

from jdd import assert_meaning, assert_not_meaning
from typesafe_sdk import Noul

GUIDE = (Path(__file__).parents[1] / "docs/install-guide.md").read_text()


def test_covers_installing():
    assert_meaning(
        GUIDE,
        Noul(instructions="Does the document explain how to install Acme?"),
        Noul(instructions="Does the document explain how to check that Acme works?"),
    )


def test_does_not_promise_windows_support():
    assert_not_meaning(
        GUIDE,
        Noul(instructions="Does the document say that Acme runs on Windows?"),
    )
```

Run it with `jdd`, which is pytest limited to `jdd_*.py` files and takes the
same arguments:

```sh
uv run jdd
uv run jdd tests/jdd_install_guide.py -k windows
```

Plain `pytest` skips these files, so unit tests stay fast and offline.

## The loop

1. **List what the document should mean.** Take it from the request: what must
   the reader know or be able to do afterwards, and what would mislead them?
   Don't take it from your draft, or the test only confirms what you wrote.
2. **Write the test, then run it and see it fail** before you write the
   documentation. If the document is new, start from an empty file. An
   `assert_meaning` question that passes already is too loose or not needed.
   `assert_not_meaning` normally passes from the start: it guards what you
   write next.
3. **Write the document** until `jdd` passes.
4. **When a test fails, fix the document.** Change a question only if it
   misstates the requirement. Loosening a threshold or rewording a question to
   get a pass hides the gap from the reader who needed it.

## Ask good questions

- **One condition per question.** Split "how to install and update Acme?" in
  two, or you can't tell which half is missing.
- **All questions about a document in one call.** They go out as one request,
  and every failing question is reported. Split into several tests only to
  give each concern a name.
- **Be literal and specific.** Jev judges the words you wrote, not the intent
  behind them. "Does the document say that Acme needs macOS 14 or later?"
  checks more than "Does the document cover requirements?"
- **Ask positively.** For something the document should not mean, use
  `assert_not_meaning` instead of putting "not" in the question.
- **Settle borderline cases with `criteria`:**
  `Noul(instructions="...", criteria={"true": "...", "false": "..."})`.
- **Use a plain `assert` for what code can check**, such as exact strings,
  links, counts and number or date comparisons. Jev is unreliable at those.

## Test part of a document

Take the part you want as text, then assert on it as usual:

```python
from jdd import assert_meaning, section
from typesafe_sdk import Noul


def test_macos_section_covers_homebrew():
    assert_meaning(
        section(GUIDE, "Install", "macOS"),
        Noul(instructions="Does the document explain how to install Acme with Homebrew?"),
    )
```

| Call | Returns |
| --- | --- |
| `section(GUIDE, "Install")` | the section under that heading, with its subsections |
| `section(GUIDE, "Install", "macOS")` | the "macOS" subsection directly under "Install" |
| `lines(GUIDE, 10, 20)` | lines 10 to 20 |
| `span(GUIDE, (10, 5), (12, 30))` | the text from line 10, character 5 to line 12, character 30 |

Lines and characters count from 1, and both ends are included.

- **Test a part when it matters where the document says something**, or when
  the document is long, because Jev is more accurate on short text. It sees
  only that part, so don't ask about anything explained elsewhere.
- **Prefer `section`.** Line numbers shift with every edit, so keep `lines` and
  `span` for text without headings.
- **Copy headings exactly from the source**, including case and backticks. If a
  heading appears more than once, put its parent heading before it.

### Check the structure

A part that isn't there raises `MissingPartError`, which fails the test and
lists the sections the document does have. So `section` on its own checks that
a section exists:

```python
def test_has_the_required_sections():
    section(GUIDE, "Requirements")
    section(GUIDE, "Install", "macOS")
```

The error means that the document lacks required structure: add the section to
the document.

Select parts inside the test functions. At the top of a file, one missing part
stops the whole run, so no other test reports anything.

## Read the result

| Probability of yes | `assert_meaning` | `assert_not_meaning` |
| --- | --- | --- |
| 0.7 to 1 | passes | fails |
| between 0.3 and 0.7 | fails | fails |
| 0 to 0.3 | fails | passes |

In the middle band Jev is undecided. Usually the document is vague on that
point, or the question can be read in two ways.

Pass `threshold=` to be stricter where a mistake is costly, such as
`threshold=0.9` for a safety warning.

A `TypeSafeError` (or a subclass) means the request failed, not the document:
check the API key, the network, and the size, which is limited to 32k tokens
for the document plus one question. Test a longer document section by section.

## Set up

```sh
uv add --dev "jdd @ git+ssh://git@github.com/anteloc/jdd"
```

- Don't install `jdd` from PyPI (`uv add jdd`). This project isn't published
  there, so that name could belong to someone else's package.
- It needs Python 3.13 or later and `TYPESAFE_API_KEY` in the environment.
- Every test sends the full document to TypeSafe's external API. Ask the user
  before testing a document that holds secrets or confidential content.
