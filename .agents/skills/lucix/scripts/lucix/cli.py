"""The `lucix` command: give an agent only what its task needs, for people and agents alike.

    lucix denoise Sukarno.md --task "Summarize Sukarno's foreign policy"     # what an agent reads
    lucix denoise docs/ https://example.org/page --task "..." --threshold 0.7  # cut harder
    lucix denoise notes.md --task "..." --print report --out out/            # estimates; context.md, report.json
    lucix expand docs/guide.md --section "Installation"                      # a left-out section, in full
    lucix profile Sukarno.md                                                 # no task: intrinsic signal
    lucix mcp                                                                # denoise and expand over MCP (stdio)

`denoise` and `expand` print the same Markdown as the MCP tools of the same names (lucix/server.py); both are
thin wrappers over lucix/distill.py, which says what each number means and how far to trust it (also REPORT.md,
"The tool"). Sources: files (.md split by headings, .py by code, .html converted, anything else as plain text),
folders, http(s) URLs and "-" for stdin. Exit status: 0 done, 1 bad input (a missing file, a failed fetch, an
unknown section), 2 bad usage.
"""

import argparse
import json
import re
from pathlib import Path

import pandas as pd
import urllib3

from lucix import __version__, distill, jev, sources
from lucix.chunks import split
from lucix.questions import INTRINSIC

YES = 0.7  # a Noul above this counts as yes (the Jev skill's default)
FLAGS = {"has_filler": "filler", "has_repetition": "repetition", "has_off_topic": "off-topic",
         "has_boilerplate": "boilerplate"}


def intrinsic_table(chunks, answers) -> pd.DataFrame:
    return pd.DataFrame({
        "section": [c.id for c in chunks],
        "tokens": [c.tokens for c in chunks],
        "signal": [jev.signal_share(a) for a in answers],  # calibrated share of signal tokens
        "importance": [a["importance"] for a in answers],  # 0 trivia .. 1 essential
        "noise found": [", ".join(name for q, name in FLAGS.items() if a[q] > YES) for a in answers],
    }).assign(value=lambda t: t.signal * t.importance).sort_values("value", ascending=False)


def intrinsic(documents: list[sources.Document]) -> None:
    """No task known: how dense, important and noise-free each section is (experiments E1, E3, E4)."""
    for doc in documents:
        title, chunks = split(doc.text, doc.suffix, doc.title, doc.name)
        table = intrinsic_table(chunks, jev.ask_many([c.state(title) for c in chunks], INTRINSIC))
        print(f"## {title}\n\n{table.to_markdown(index=False, floatfmt='.2f')}\n")
        print(f"{len(chunks)} sections, {table.tokens.sum()} tokens, "
              f"SNR {jev.snr(list(table.tokens), list(table.signal)):.2f} (signal tokens / noise tokens)\n")


def save(out: Path, documents: list[sources.Document], d: distill.Distillation, agent_price: float | None) -> None:
    """context.md, report.md, report.json, and sources/: what Jev read of each page or stdin."""
    out.mkdir(parents=True, exist_ok=True)
    (out / "context.md").write_text(distill.context(d))
    (out / "report.md").write_text(distill.report(d, agent_price))
    (out / "report.json").write_text(json.dumps(distill.as_dict(d, agent_price), indent=1, ensure_ascii=False) + "\n")
    for i, doc in enumerate(documents):
        if doc.source == "-" or doc.source.startswith("http") or Path(doc.source).suffix.lower() in sources.HTML:
            (out / "sources").mkdir(exist_ok=True)
            (out / "sources" / f"{i:02d}_{re.sub(r'[^A-Za-z0-9]+', '_', doc.name)[:60]}{doc.suffix}").write_text(doc.text)


SOURCE = "file, folder, http(s) URL, or - for stdin"
EXAMPLES = """examples:
  lucix denoise notes.md --task "Find how to configure retries"            what an agent reads
  lucix denoise docs/ --task "..." --threshold 0.7                         cut harder
  lucix expand docs/guide.md --section "Retries"                           read a left-out section back
  lucix mcp                                                                serve denoise and expand over MCP"""


def denoise(args: argparse.Namespace) -> None:
    documents = sources.read_all(args.sources)
    d = distill.distill(documents, args.task, args.threshold, args.max_tokens)
    if args.out:
        save(args.out, documents, d, args.agent_price)
    if args.show == "agent":
        print(distill.for_agent(d), end="")
    elif args.show == "report":
        print(distill.report(d, args.agent_price))
    elif args.show == "context":
        print(distill.context(d), end="")
    else:
        print(json.dumps(distill.as_dict(d, args.agent_price), indent=1, ensure_ascii=False))


def mcp(args: argparse.Namespace) -> None:
    from lucix import server  # the MCP SDK loads only in this mode

    server.run()


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="lucix", epilog=EXAMPLES, formatter_class=argparse.RawDescriptionHelpFormatter,
        description="Cut documents down to what an agent's task needs, with Jev (TypeSafe), and read back "
                    "what was left out.")
    parser.add_argument("--version", action="version", version=f"lucix {__version__}")
    commands = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")

    cut = commands.add_parser(
        "denoise", help="keep only the sections a task needs (one Jev request per section)",
        description="Keep only the sections of the sources that state information the task needs. Prints the "
                    "coverage (clear, partial or doubtful), what was cut, the most-needed sections left out "
                    "(best first: read them back with `lucix expand`), then the kept sections in reading order.")
    cut.add_argument("sources", nargs="+", metavar="SOURCE", help=SOURCE)
    cut.add_argument("--task", required=True, help="what the agent is trying to do now, in a sentence")
    cut.add_argument("--threshold", type=float, default=distill.KEEP,
                     help=f"keep sections with needed ≥ this: 0.1 cautious, {distill.KEEP} (default), 0.7 cuts hardest")
    cut.add_argument("--max-tokens", type=int, help="token budget for the kept text, most-needed sections first")
    cut.add_argument("--print", choices=["agent", "report", "context", "json"], default="agent", dest="show",
                     help="agent (default): coverage, what was cut, the best sections left out, then the kept text; "
                          "report: estimates and metrics; context: only the kept text; json: everything but the text")
    cut.add_argument("--out", type=Path, help="also write context.md, report.md, report.json (and sources/) here")
    cut.add_argument("--agent-price", type=float, metavar="USD",
                     help="the agent model's price per million input tokens, to show the saving per read")
    cut.set_defaults(run=denoise)

    back = commands.add_parser("expand", help="print sections in full, e.g. ones denoise left out (no Jev call)",
                               description="Print sections of the sources in full, by the names denoise lists. "
                                           "An unknown name fails with the list of names there are.")
    back.add_argument("sources", nargs="+", metavar="SOURCE", help=SOURCE)
    back.add_argument("--section", "-s", action="append", required=True, dest="sections", metavar="NAME",
                      help="a section name as denoise lists it, or its full path (repeatable)")
    back.set_defaults(run=lambda args: print(distill.expand(args.sources, args.sections), end=""))

    profile = commands.add_parser("profile", help="no task: score each section's signal, importance and noise",
                                  description="Without a task: how dense, important and noise-free each section "
                                              "is (several Jev questions per section).")
    profile.add_argument("sources", nargs="+", metavar="SOURCE", help=SOURCE)
    profile.set_defaults(run=lambda args: intrinsic(sources.read_all(args.sources)))

    serve = commands.add_parser("mcp", help="serve denoise and expand as an MCP server on stdio",
                                description="Serve the tools denoise and expand over MCP (stdio). They return "
                                            "what `lucix denoise` and `lucix expand` print.")
    serve.set_defaults(run=mcp)

    args = parser.parse_args(argv)
    try:
        args.run(args)
    except (ValueError, OSError, urllib3.exceptions.HTTPError) as e:  # bad input: a message, not a traceback
        parser.exit(1, f"lucix: error: {e}\n")


if __name__ == "__main__":
    main()
