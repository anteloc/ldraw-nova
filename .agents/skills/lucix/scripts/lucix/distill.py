"""Cut the documents an agent would read down to what its task needs, and estimate what that gains and loses.

    from lucix import distill, sources
    d = distill.distill(sources.read_all(["Sukarno.md"]), "Summarize Sukarno's foreign policy")
    print(distill.report(d))          # estimates and metrics, Markdown
    agent_context = distill.context(d)  # the kept chunks, Markdown
    print(distill.for_agent(d))       # what an agent reads: coverage, the best chunks left out, the context
    print(distill.expand(["Sukarno.md"], ["Early life"]))  # read a left-out chunk back in full

Every chunk (lucix.chunks) gets one Jev request with one question, `needed` (lucix.questions): does the
chunk state information an agent needs for the task? A chunk is kept when needed ≥ threshold. The default,
0.3, drops a chunk only on a clear no; 0.7 cuts hardest. With `max_tokens`, the most-needed chunks are kept
first until the budget is full. What each threshold keeps on held-out data: results/calibration.md, "Keep rules".

Anything left out can be read back in full with `expand()` (no Jev call). `for_agent()` lists the most-needed
chunks left out, best first: on held-out data, after a strict cut (0.7), reading back the best three made
86-100% of tasks complete again, against 59-93% without.

Measured exactly: chunks and tokens before and after (tiktoken o200k_base, close to but not exactly any
model's own count), and Jev's billed input tokens and cost.

Coverage, per document, from its top `needed`: "clear" (≥ 0.9, a chunk clearly states what the task needs),
"partial" (0.7-0.9) or "doubtful" (< 0.7: the document may not hold what the task needs). In the labelled
data, 87-95% of answerable tasks had a top `needed` ≥ 0.7, against 0-36% of absent ones.

Estimated from p_needed, the calibrated probability that a chunk holds information the task needs
(`jev.p_needed`; Jev's raw `needed` is over-confident). Whole chunks count as needed or not, and only in
documents whose coverage is clear or partial: the calibration was fitted on tasks posed against their own
document, so in a folder of unrelated files it would credit every unrelated chunk with a few percent.
- needed tokens       Σ tokens × p_needed
- needed text kept    needed tokens kept / needed tokens
- density             needed tokens / tokens, before and after filtering; SNR = needed / other tokens
How far to trust them on documents the calibration never saw (results/calibration.md): needed text kept
within about 0.04-0.07 per task at the default threshold; density before within 0.03-0.08. Density after,
and so the lift, came out 0.04-0.19 low on average: read them as lower bounds.
"""

import math
from dataclasses import dataclass

import pandas as pd

from lucix import jev
from lucix.chunks import split
from lucix.questions import needed_question
from lucix.sources import Document, read_all

KEEP = 0.3  # default threshold: drop a chunk only on a clear no (E5: 91-99% of the needed text kept)
WHAT_IF = [0.1, 0.3, 0.5, 0.7, 0.9]  # thresholds compared in the report
CLEAR, RELEVANT = 0.9, 0.7  # coverage bands on a document's top `needed` (results/calibration.md, "Coverage")
BORDERLINE = 10  # left-out chunks listed in the report and for_agent(), best first: the ones worth a second look
COVERAGE = {
    "clear": "a chunk clearly states what the task needs",
    "partial": "some chunks look needed, none clearly",
    "doubtful": "no chunk looks clearly needed, so the documents may not hold what the task needs",
}


@dataclass
class Distillation:
    task: str
    threshold: float
    max_tokens: int | None
    # One row per chunk, in reading order: document (index), source, title, chunk, section, tokens, text,
    # needed (Jev's answer), p_needed (calibrated), kept.
    chunks: pd.DataFrame
    jev_input_tokens: int  # billed by TypeSafe for these requests (once: cached answers replay for free)
    model: str  # the versioned Jev model that answered


def distill(documents: list[Document], task: str, threshold: float = KEEP, max_tokens: int | None = None) -> Distillation:
    rows = []
    for i, doc in enumerate(documents):
        title, chunks = split(doc.text, doc.suffix, doc.title, doc.name)
        rows += [{"document": i, "source": doc.source, "title": title, "chunk": c.id, "section": c.section,
                  "tokens": c.tokens, "text": c.text, "state": c.state(title)} for c in chunks if c.text.strip()]
    if not rows:
        raise ValueError("the sources hold no text to score")
    df = pd.DataFrame(rows)
    results = jev.request_many(list(df.pop("state")), {"needed": needed_question(task)})
    df["needed"] = [jev.numbers(r)["needed"] for r in results]
    df["p_needed"] = jev.p_needed(df.needed)
    df["kept"] = keep(df, threshold, max_tokens)
    return Distillation(task, threshold, max_tokens, df, sum(r["input_tokens"] for r in results), results[0]["model"])


def covers(chunks: pd.DataFrame) -> pd.Series:
    """Per chunk: does its document cover the task (coverage clear or partial)? Only these count as needed text."""
    return chunks.groupby("document").needed.transform("max") >= RELEVANT


def keep(chunks: pd.DataFrame, threshold: float = KEEP, max_tokens: int | None = None) -> pd.Series:
    """needed ≥ threshold; within a budget, the most-needed chunks first, skipping any that no longer fit."""
    kept = chunks.needed >= threshold
    if max_tokens is not None:
        used = 0
        for i in chunks[kept].sort_values("needed", ascending=False, kind="stable").index:
            if used + chunks.tokens[i] <= max_tokens:
                used += chunks.tokens[i]
            else:
                kept[i] = False
    return kept


def _ratio(a: float, b: float) -> float:
    return a / b if b else math.nan


def coverage(top_needed: float) -> str:
    return "clear" if top_needed >= CLEAR else "partial" if top_needed >= RELEVANT else "doubtful"


def estimates(chunks: pd.DataFrame, kept: pd.Series) -> dict:
    """Exact counts and calibrated estimates for one set of chunks and what was kept of it."""
    relevant = covers(chunks)
    needed = chunks.tokens * chunks.p_needed * relevant
    before, after = int(chunks.tokens.sum()), int(chunks.tokens[kept].sum())
    n_before, n_after = (float(needed.sum()), float(needed[kept].sum())) if relevant.any() else (math.nan, math.nan)
    density_before, density_after = _ratio(n_before, before), _ratio(n_after, after)
    return {
        "documents": int(chunks.document.nunique()), "documents_counted": int(chunks[relevant].document.nunique()),
        "chunks": len(chunks), "chunks_kept": int(kept.sum()),
        "tokens": before, "tokens_kept": after, "tokens_removed": _ratio(before - after, before),
        "needed_tokens": n_before, "needed_tokens_kept": n_after, "needed_kept": _ratio(n_after, n_before),
        "density_before": density_before, "density_after": density_after,
        "lift": _ratio(density_after, density_before),
        "snr_before": _ratio(n_before, before - n_before), "snr_after": _ratio(n_after, after - n_after),
        "top_needed": float(chunks.needed.max()), "coverage": coverage(chunks.needed.max()),
    }


def rule(d: Distillation) -> str:
    """The keep rule in words."""
    return f"needed ≥ {d.threshold:g}" + (f", within {d.max_tokens:,} tokens" if d.max_tokens is not None else "")


def what_if(d: Distillation) -> pd.DataFrame:
    """The same chunks kept at other thresholds (no budget): pick a threshold without asking Jev again."""
    rows = []
    for th in WHAT_IF:
        e = estimates(d.chunks, keep(d.chunks, th))
        rows.append({"threshold": th, **{k: e[k] for k in ["chunks_kept", "tokens_kept", "tokens_removed",
                                                             "needed_kept", "density_after"]}})
    return pd.DataFrame(rows)


def per_document(d: Distillation) -> pd.DataFrame:
    rows = []
    for _, doc in d.chunks.groupby("document"):
        e = estimates(doc, doc.kept)
        rows.append({"title": doc.title.iloc[0], "source": doc.source.iloc[0],
                     **{k: e[k] for k in ["chunks", "tokens", "tokens_kept", "tokens_removed", "needed_kept",
                                          "top_needed", "coverage"]}})
    return pd.DataFrame(rows)


def cost(d: Distillation, agent_price: float | None = None) -> dict:
    """Jev's cost against the agent tokens saved each time the agent reads the context."""
    jev_usd = d.jev_input_tokens * jev.PRICE / 1e6
    saved = int(d.chunks.tokens.sum() - d.chunks.tokens[d.chunks.kept].sum())
    out = {"jev_requests": len(d.chunks), "jev_input_tokens": d.jev_input_tokens, "jev_usd": jev_usd,
           "agent_tokens_saved_per_read": saved, "break_even_agent_price": _ratio(jev_usd * 1e6, saved)}
    if agent_price is not None:
        out["agent_price"] = agent_price
        out["agent_usd_saved_per_read"] = saved * agent_price / 1e6
    return out


def _names(names) -> str:
    return ", ".join(f"`{name}`" for name in names)


def _document(title: str, source: str, chunks) -> list[str]:
    """A document as Markdown parts: `#` title, source, and one `##` section per chunk (rows or Chunks)."""
    return [f"# {title}\n\nSource: {source}", *(f"## {c.section}\n\n{c.text.strip()}" for c in chunks)]


def context(d: Distillation) -> str:
    """The kept chunks in reading order as Markdown, one `#` title per document: what to give the agent.
    Each document ends with the names of the chunks left out, which `expand()` reads back."""
    parts = []
    for _, doc in d.chunks.groupby("document"):
        kept, left_out = doc[doc.kept], doc[~doc.kept]
        if kept.empty:
            continue
        parts += _document(doc.title.iloc[0], doc.source.iloc[0], kept.itertuples())
        if len(left_out):
            parts.append(f"_Left out as not needed for the task: {len(left_out)} of {len(doc)} sections, "
                         f"{left_out.tokens.sum():,} tokens: {_names(left_out.chunk)}._")
    return "\n\n".join(parts) + "\n" if parts else ""


def for_agent(d: Distillation) -> str:
    """What an agent reads (`lucix denoise`, the MCP tool `denoise`), as Markdown: coverage, what was cut,
    the most-needed chunks left out (best first: the ones to read back with `expand()` if something is
    missing), then `context()`."""
    e, df = estimates(d.chunks, d.chunks.kept), d.chunks
    lines = [f"Task: {d.task}",
             f"Coverage: {e['coverage']} (top needed {e['top_needed']:.2f}): {COVERAGE[e['coverage']]}.",
             f"Kept {e['chunks_kept']} of {e['chunks']} sections, {e['tokens_kept']:,} of {e['tokens']:,} tokens "
             f"({_pct(e['tokens_removed'])} removed), by {rule(d)}."
             + ("" if math.isnan(e["needed_kept"]) else f" Needed text kept: about {_pct(e['needed_kept'])} (estimate).")]
    empty = [g.source.iloc[0] for _, g in df.groupby("document") if not g.kept.any()]
    if e["documents"] > 1:
        lines.append(f"{e['documents']} documents; nothing kept from {len(empty)}" + (f": {', '.join(empty)}." if empty else "."))
    best = df[~df.kept].sort_values("needed", ascending=False, kind="stable").head(BORDERLINE)
    if len(best):
        lines += ["", "Most-needed sections left out, best first (read any of them in full with expand):"]
        lines += [f"- `{c.chunk}` in {c.source} (needed {c.needed:.2f}, {c.tokens:,} tokens)" for c in best.itertuples()]
    return "\n".join(lines) + "\n\n---\n\n" + (context(d) or "Nothing was kept.\n")


def expand(sources: list[str], sections: list[str]) -> str:
    """The named chunks of the sources in full, as Markdown like `context()`: read back what was left out.
    A name is a chunk's name (as the left-out lists show it) or its full section path. No Jev call; files are
    read again and URLs fetched again. Raises ValueError, listing the names there are, if any is not found."""
    wanted, found, names, parts = set(sections), set(), [], []
    for doc in read_all(sources):
        title, chunks = split(doc.text, doc.suffix, doc.title, doc.name)
        hits = [c for c in chunks if c.id in wanted or c.section in wanted]
        names += [c.id for c in chunks]
        found |= {c.id for c in hits} | {c.section for c in hits}
        if hits:
            parts += _document(title, doc.source, hits)
    if missing := [name for name in sections if name not in found]:
        raise ValueError(f"not found: {_names(missing)}. Sections in {', '.join(sources)}: {_names(names)}")
    return "\n\n".join(parts) + "\n"


def _pct(x: float) -> str:
    return "n/a" if math.isnan(x) else f"{x:.0%}"


def _num(x: float, digits: int = 2) -> str:
    return "n/a" if math.isnan(x) else f"{x:,.{digits}f}"


# How the report shows each column: (label, format). Columns not listed are left out of the report.
COLUMNS = {
    "threshold": ("threshold", "{:g}".format), "title": ("document", str), "source": ("source", str),
    "chunk": ("chunk", str), "chunks": ("chunks", "{:,}".format), "chunks_kept": ("chunks kept", "{:,}".format),
    "tokens": ("tokens", "{:,}".format), "tokens_kept": ("tokens kept", "{:,}".format),
    "tokens_removed": ("tokens removed", _pct), "needed_kept": ("needed text kept (est.)", _pct),
    "density_after": ("density after (est.)", _num), "top_needed": ("top needed", _num),
    "coverage": ("coverage", str), "needed": ("needed", _num), "p_needed": ("p_needed", _num),
    "kept": ("kept", lambda k: "yes" if k else ""),
}


def _markdown(df: pd.DataFrame) -> str:
    columns = [c for c in df.columns if c in COLUMNS]
    shown = pd.DataFrame({COLUMNS[c][0]: df[c].map(COLUMNS[c][1]) for c in columns})
    align = ["left" if c in ("title", "source", "chunk", "coverage", "kept") else "right" for c in columns]
    return shown.to_markdown(index=False, disable_numparse=True, colalign=align)


def report(d: Distillation, agent_price: float | None = None) -> str:
    """Estimates and metrics as Markdown."""
    e, c, df = estimates(d.chunks, d.chunks.kept), cost(d, agent_price), d.chunks
    lines = [
        f"# Distilled context for: {d.task}", "",
        f"{df.document.nunique()} document(s), {e['chunks']} chunks, {e['tokens']:,} tokens. Kept {e['chunks_kept']} chunks, "
        f"{e['tokens_kept']:,} tokens ({_pct(e['tokens_removed'])} removed), keeping chunks with {rule(d)}.", "",
        "## Estimates", "",
        "| | before | after |", "|---|---|---|",
        f"| tokens | {e['tokens']:,} | {e['tokens_kept']:,} ({_pct(e['tokens_removed'])} removed) |",
        f"| needed tokens (est.) | {_num(e['needed_tokens'], 0)} | {_num(e['needed_tokens_kept'], 0)}"
        + ("" if math.isnan(e["needed_kept"]) else f" ({_pct(e['needed_kept'])} kept)") + " |",
        f"| needed-text density (est.) | {_num(e['density_before'])} | {_num(e['density_after'])}"
        + ("" if math.isnan(e["lift"]) else f" ({_num(e['lift'], 1)}×, a lower bound)") + " |",
        f"| SNR: needed / other tokens (est.) | {_num(e['snr_before'])} | {_num(e['snr_after'])} |", "",
        f"Coverage: **{e['coverage']}** (top needed {e['top_needed']:.2f}"
        + (" in the best document" if e["documents"] > 1 else "") + f"): {COVERAGE[e['coverage']]}.", "",
    ]
    if not e["documents_counted"]:
        lines += ["No document looks like it covers the task, so the needed-text estimates are n/a: "
                  "check that the task and the documents match.", ""]
    elif e["documents_counted"] < e["documents"]:
        lines += [f"Needed text is counted in the {e['documents_counted']} document(s) whose coverage is clear or partial; "
                  f"the other {e['documents'] - e['documents_counted']} look unrelated to the task (see Per document).", ""]
    if e["needed_kept"] < 0.9:
        lines += [f"Warning: an estimated {_pct(1 - e['needed_kept'])} of the needed text was left out. "
                  "Lower the threshold or raise the budget (see Other thresholds).", ""]
    lines += [
        "Estimates count whole chunks, from Jev's answers calibrated on 12,035 labelled (task, chunk) pairs. "
        "On documents the calibration never saw, needed text kept was within about 0.04-0.07 per task at "
        "the default threshold (results/calibration.md).", "",
        "## Cost", "",
        f"Jev ({d.model}): {c['jev_requests']} requests, {c['jev_input_tokens']:,} input tokens, ${c['jev_usd']:.4f} "
        "(billed once; cached answers replay for free).",
        f"The agent reads {c['agent_tokens_saved_per_read']:,} fewer tokens each time it reads this context: "
        f"filtering pays for itself on the first read if its model costs more than ${_num(c['break_even_agent_price'], 3)} "
        "per million input tokens" + (f"; at ${agent_price:g} it saves ${c['agent_usd_saved_per_read']:.4f} per read."
                                      if agent_price is not None else "."), "",
        "## Other thresholds", "",
        _markdown(what_if(d)), "",
    ]
    if df.document.nunique() > 1:
        lines += ["## Per document", "", _markdown(per_document(d)), ""]
    ranked = df.sort_values("needed", ascending=False, kind="stable")
    shown = pd.concat([ranked[ranked.kept], ranked[~ranked.kept].head(BORDERLINE)])
    columns = (["title"] if df.document.nunique() > 1 else []) + ["chunk", "tokens", "needed", "p_needed", "kept"]
    lines += [f"## Chunks: the {e['chunks_kept']} kept and the {min(BORDERLINE, (~df.kept).sum())} best left out", "",
              "`needed`: Jev's answer; `p_needed`: calibrated probability that the chunk holds needed information.", "",
              _markdown(shown[columns]), ""]
    return "\n".join(lines)


def _clean(x):
    """JSON-safe: NaN and infinity become null, floats are rounded."""
    if isinstance(x, float):
        return None if not math.isfinite(x) else round(x, 6)
    if isinstance(x, dict):
        return {k: _clean(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_clean(v) for v in x]
    return x


def as_dict(d: Distillation, agent_price: float | None = None) -> dict:
    """Everything in the report, machine-readable (chunk texts are in `context()` instead)."""
    chunks = d.chunks.drop(columns="text").rename(columns={"title": "document_title"})
    return _clean({
        "task": d.task, "threshold": d.threshold, "max_tokens": d.max_tokens, "model": d.model,
        "estimates": estimates(d.chunks, d.chunks.kept), "cost": cost(d, agent_price),
        "what_if": what_if(d).to_dict(orient="records"), "documents": per_document(d).to_dict(orient="records"),
        "chunks": chunks.to_dict(orient="records"),
    })
