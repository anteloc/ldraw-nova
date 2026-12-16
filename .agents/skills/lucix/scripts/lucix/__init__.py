"""lucix: cut what an AI agent reads down to what its task needs, with Jev (TypeSafe's System One model).

Modules, in the order data flows through them:

- `lucix.sources`    read files, folders, URLs and stdin into documents (web pages: main content only).
- `lucix.chunks`     split a document into sections (Markdown headings, Python code, plain text) and count tokens.
- `lucix.questions`  the Jev questions asked about every chunk.
- `lucix.jev`        ask Jev (cached), and turn its answers into numbers: calibrated p_needed, signal share, SNR.
- `lucix.distill`    keep what the task needs, estimate what that gains and loses, read left-out chunks back.
- `lucix.cli`        the `lucix` command: denoise, expand, profile, mcp.
- `lucix.server`     the MCP server: tools `denoise` and `expand`.

REPORT.md says which questions held up and how far to trust the estimates; README.md how to run everything.

This package lives inside the agent skill (skills/lucix/scripts/), which `scripts/lucix.sh` runs without installing
it; pyproject.toml points its build at the same folder, so `pip install` / `uv tool install` ship this very code.
"""

__version__ = "0.1.0"  # equals pyproject.toml's version (tests/test_skill.py): the skill runs without package metadata
