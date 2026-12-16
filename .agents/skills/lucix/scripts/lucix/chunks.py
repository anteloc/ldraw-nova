"""Split a document into the chunks an agent would keep or drop.

- Markdown (`.md`): one chunk per heading section (LangChain's `MarkdownHeaderTextSplitter`).
  Sections over MAX_SECTION_TOKENS are split further into parts of about PART_TOKENS.
- Python (`.py`): LangChain's Python-aware splitter (classes, functions), parts of about PART_TOKENS.
- Anything else: plain text, split at paragraphs and lines into parts of about PART_TOKENS.

Token counts use tiktoken's `o200k_base`, an approximation of any modern LLM tokenizer.
"""

from collections import Counter
from dataclasses import dataclass
from functools import cache
from pathlib import Path

import tiktoken
from langchain_text_splitters import Language, MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter

HEADINGS = [("#", "h1"), ("##", "h2"), ("###", "h3"), ("####", "h4")]
MAX_SECTION_TOKENS = 1500  # Sukarno's longest section is 1,472 tokens, so its chunks stay whole
PART_TOKENS = 500


@dataclass(frozen=True)
class Chunk:
    id: str  # unique within a document: the deepest heading, else the heading path, else "part 07"
    section: str  # where the chunk sits, e.g. "Guided Democracy ... > Bandung Conference" or "part 7 of 20"
    text: str
    tokens: int

    def state(self, document: str) -> dict:
        """The Jev state for this chunk: questions point at `document`, `section` and `chunk`."""
        return {"document": document, "section": self.section, "chunk": self.text}


@cache
def _encoding() -> tiktoken.Encoding:
    return tiktoken.get_encoding("o200k_base")


def count_tokens(text: str) -> int:
    return len(_encoding().encode(text))


def _splitter(language: Language | None = None) -> RecursiveCharacterTextSplitter:
    separators = RecursiveCharacterTextSplitter.get_separators_for_language(language) if language else None
    return RecursiveCharacterTextSplitter.from_tiktoken_encoder(
        encoding_name="o200k_base", chunk_size=PART_TOKENS, chunk_overlap=0, separators=separators
    )


def _markdown_sections(text: str, title: str | None) -> tuple[str, list[tuple[list[str], str]]]:
    """(title, [(heading path, text)]). A single `#` heading is the title; several are sections."""
    docs = MarkdownHeaderTextSplitter(headers_to_split_on=HEADINGS, strip_headers=True).split_text(text)
    h1s = {d.metadata["h1"] for d in docs if "h1" in d.metadata}
    levels = [h for _, h in HEADINGS[1:]] if len(h1s) <= 1 else [h for _, h in HEADINGS]
    title = title or (next(iter(h1s)) if len(h1s) == 1 else None)  # several: no title (the caller's fallback)
    return title, [([d.metadata[h] for h in levels if h in d.metadata], d.page_content) for d in docs]


def load_chunks(path: str | Path, title: str | None = None) -> tuple[str, list[Chunk]]:
    """Return the document title (given, else its single `#` heading, else the file name) and its chunks."""
    path = Path(path)
    return split(path.read_text(), path.suffix, title, path.stem)


def split(text: str, suffix: str, title: str | None = None, name: str = "document") -> tuple[str, list[Chunk]]:
    """`load_chunks()` for text not read from a file (a web page, stdin): `suffix` picks the splitter
    (".md", ".py" or anything else for plain text) and `name` is the title of last resort."""
    if suffix == ".md":
        title, sections = _markdown_sections(text, title)
        title = title or name
        pieces = []  # (id, section, text)
        heading_counts = Counter(p[-1] for p, _ in sections if p)
        for heading_path, body in sections:
            heading_path = heading_path or [title]  # text before the first heading
            # The deepest heading names the chunk, unless another section shares it ("### Fixed").
            name = heading_path[-1] if heading_counts[heading_path[-1]] <= 1 else " > ".join(heading_path)
            section = " > ".join(heading_path)
            if count_tokens(body) <= MAX_SECTION_TOKENS:
                pieces.append((name, section, body))
            else:
                parts = _splitter(Language.MARKDOWN).split_text(body)
                pieces += [(f"{name} (part {i})", f"{section} (part {i} of {len(parts)})", part)
                           for i, part in enumerate(parts, 1)]
    else:
        title = title or name
        parts = _splitter(Language.PYTHON if suffix == ".py" else None).split_text(text)
        pieces = [(f"part {i:02d}", f"part {i} of {len(parts)}", part) for i, part in enumerate(parts, 1)]

    names = Counter(name for name, _, _ in pieces)
    seen: Counter = Counter()
    chunks = []
    for name, section, body in pieces:
        if names[name] > 1:  # still ambiguous: number the repeats
            seen[name] += 1
            name = f"{name} #{seen[name]}"
        chunks.append(Chunk(id=name, section=section, text=body, tokens=count_tokens(body)))
    return title, chunks
