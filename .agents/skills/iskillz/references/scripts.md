# Bundle a reliable command

Use a short command when an existing tool already does the job. Bundle a
script when the agent repeatedly assembles the same logic or a missed
flag could change the result.

## Choose a reproducible invocation

For a one-off check, name the prerequisite, pin the tool version and say
which directory to run it in. For example, with `uvx` installed, run this
from the directory to lint.

```sh
uvx ruff@0.8.0 check .
```

For a bundled helper, list its purpose in `SKILL.md`. Resolve its path
from the directory containing that file. Specify how to locate input
files if the caller starts elsewhere. Keep dependencies with the script
when practical.

For example, save this self-contained helper as `scripts/extract.py` in
a skill that requires `uv`.

```python
# /// script
# dependencies = [
#   "beautifulsoup4",
# ]
# ///

from bs4 import BeautifulSoup

html = '<html><body><h1>Welcome</h1><p class="info">This is a test.</p></body></html>'
print(BeautifulSoup(html, "html.parser").select_one("p.info").get_text())
```

Run `uv run scripts/extract.py` from that skill's directory. Expect
`This is a test.` on stdout. For a maintained helper, constrain dependency
versions or lock the script. See “Self-contained scripts” in
`references/docs/skill-creation-using-scripts.md` for other runtimes.

## Check the interface before shipping

| Try | Expect |
| --- | --- |
| `--help` | A short purpose, inputs, defaults, outputs and a working example. |
| A valid fixture | A predictable result on stdout, diagnostics on stderr and a successful exit. Use JSON or CSV for data. |
| Missing or invalid input | A nonzero exit with the bad value, expected format and a correction. Read flags, environment or stdin without prompting. |
| A large input | A bounded summary and a way to page results or write them to a file. |
| A repeated run | Predictable behavior without duplicate changes. Preview stateful changes with a dry run and guard destructive operations. |

Keep a small input and its expected result for regression checks. When a
flag changes, update the invocation and rerun it exactly as written.

## Source document

- `references/docs/skill-creation-using-scripts.md`
