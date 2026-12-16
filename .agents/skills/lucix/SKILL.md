---
name: lucix
license: AGPL-3.0
description: Cut long documents, docs folders or web pages down to the sections a task needs before reading them (Jev, by TypeSafe), and read back any left-out section on demand. Use when about to read a long source for a specific task and only part of it is likely relevant. Not for short texts, for text that must be read whole (a contract under review, code to edit), or for secrets.
---

# lucix: read only what the task needs

`<skill-dir>/scripts/lucix.sh` splits each source into sections and asks Jev whether each one states
information the task needs. It prints a verdict on whether the sources cover the task, what it cut, the
most-needed sections it left out, then the kept sections in reading order. One Jev request per section costs
about $0.002 per 20,000 tokens. It needs [uv](https://docs.astral.sh/uv/), which fetches Python and the packages
on the first run (nothing else to install), and `TYPESAFE_API_KEY` in the environment.

```bash
<skill-dir>/scripts/lucix.sh denoise SOURCE... --task "TASK"                     # read this instead of the sources
<skill-dir>/scripts/lucix.sh denoise SOURCE... --task "TASK" --threshold 0.7     # cut harder
<skill-dir>/scripts/lucix.sh expand SOURCE --section "SECTION" [--section ...]   # read left-out sections in full
```

`<skill-dir>` is this skill's directory (the one holding this file). The script runs from any directory:
relative paths are relative to where you run it. If the `lucix` command is installed, it does the same.

- **SOURCE** can be a file, a folder (its .md, .txt, .rst, .py and .html files), an http(s) URL, or `-` for
  stdin. Web pages are reduced to their main content first.
- **TASK** is what you are trying to do now, in one sentence, naming what you need to find out. For example,
  "Find how to set a retry policy on httpx's client", not "httpx".

## Read the verdict

| Coverage | Meaning | Do |
|---|---|---|
| clear | a section clearly states what the task needs | work from the kept text |
| partial | some sections look needed, none clearly | work from it; if something is missing, read back the listed sections |
| doubtful | no section looks clearly needed | the sources probably don't hold it: look elsewhere, don't rely on the cut |

## How hard to cut

Measured on documents the tool was never tuned on. Each cell gives Wikipedia / agent-facing docs (README,
prompt, API reference, code…) / research papers. Wikipedia and the papers have human labels; the agent-facing
docs have labels written by Claude.

| `--threshold` | text removed | tasks that kept everything needed | reading back up to 3 when something is missing: complete | … and text still removed |
|---|---|---|---|---|
| 0.1, cautious | 72 / 59 / 32% | 100 / 100 / 98% | 100 / 100 / 100% | 72 / 59 / 32% |
| 0.3, default | 83 / 76 / 59% | 99 / 84 / 86% | 100 / 98 / 96% | 83 / 75 / 57% |
| 0.5 | 86 / 82 / 68% | 98 / 78 / 78% | 100 / 97 / 94% | 86 / 81 / 65% |
| 0.7, hardest | 89 / 88 / 78% | 93 / 59 / 69% | 100 / 86 / 92% | 88 / 85 / 72% |

**To cut as much as possible, use `--threshold 0.7` and read back on demand.** Before you rely on the kept
text, check that it holds what you need. If it doesn't, read back the listed "most-needed sections left out"
one at a time, best first, until it does. This removes more than the default alone and leaves more tasks
complete. The last two columns assume you always notice what is missing, so treat them as upper bounds. If
you can't easily tell, or a wrong answer would be costly, keep the default or use 0.1.

## Read back what was left out

The header lists the ten most-needed sections that were left out, each with its source. Every document in the
context ends with the names of all its left-out sections. To read any of them in full, run
`<skill-dir>/scripts/lucix.sh expand SOURCE --section "NAME"` with the source shown next to the name. That makes no Jev call. A
name that doesn't exist fails with the list of names there are.

## Limits

- **The text goes to TypeSafe's API.** Don't use this on secrets or on data you may not share.
- **It cuts least where the needed information is spread out:** research papers, source code and long issue
  threads.
- **It keeps or drops whole sections**, so a long kept section can still hold text the task doesn't need.
- **It was measured in English, on `jev-1.14.0`.** It measures what is kept, not whether answers get better.

## As an MCP server

`<skill-dir>/scripts/lucix.sh mcp` serves the same two operations as MCP tools, `denoise(sources, task,
threshold, max_tokens)` and `expand(sources, sections)`, with the same output. The client setup is in the
repository README, under "Use with agents".
