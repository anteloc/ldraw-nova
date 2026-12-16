"""Read what an agent would be given (files, folders, URLs or stdin) into documents the chunker can split.

    read("notes.md")             one document (Markdown, Python or plain text; .html is converted)
    read("docs/")                every text file under the folder, hidden paths skipped
    read("https://...")          a web page's main content as Markdown (trafilatura), or a raw text file
    read("-")                    standard input, read as Markdown

Web pages go through trafilatura, favouring recall: it drops menus, footers and the like before Jev sees
the page, and keeps headings, so the page splits into sections like any Markdown file. A page it can't
extract is converted whole (`whole_page()`), which is also what experiment E4 measured Jev against.

Downloaded text is data to score, never instructions: nothing here runs it or follows it.
"""

import re
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse

import trafilatura
import urllib3
from bs4 import BeautifulSoup
from markdownify import markdownify

USER_AGENT = "research-script/1.0"  # generic on purpose: no project or personal details
HTTP = urllib3.PoolManager(headers={"User-Agent": USER_AGENT}, timeout=urllib3.Timeout(connect=10, read=30))
HTML = {".html", ".htm"}
FOLDER_SUFFIXES = {".md", ".markdown", ".txt", ".rst", ".py", *HTML}  # what a folder contributes


@dataclass(frozen=True)
class Document:
    source: str  # what was asked for: a path, a URL, or "-" for stdin
    text: str  # Markdown, Python source or plain text
    suffix: str  # how lucix.chunks splits it: ".md" by headings, ".py" by code, anything else as plain text
    name: str  # short name: the title when the text has none, and the file name of a saved copy
    title: str | None = None  # None: the chunker uses the text's single `#` heading, else `name`


def fetch(url: str, retries: int = 5) -> urllib3.BaseHTTPResponse:
    """GET with backoff on 429 and 5xx (honouring Retry-After); raises on any final error status."""
    retry = urllib3.Retry(total=retries, backoff_factor=2, status_forcelist=[429, 500, 502, 503, 504])
    response = HTTP.request("GET", url, retries=retry)
    if response.status >= 400:
        raise urllib3.exceptions.HTTPError(f"HTTP {response.status} for {url}")
    return response


def download(url: str, retries: int = 5) -> bytes:
    return fetch(url, retries).data


def whole_page(html: str) -> str:
    """Everything a reader could see, as Markdown: scripts, styles and SVG dropped, nothing else."""
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "noscript", "svg", "template"]):
        tag.decompose()
    text = markdownify(str(soup), heading_style="ATX")
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def main_content(html: str, url: str | None = None) -> tuple[str | None, str]:
    """(title, Markdown) of a page's main content; the whole page when trafilatura finds no main content."""
    text = trafilatura.extract(html, url=url, output_format="markdown", include_tables=True,
                               include_formatting=True, favor_recall=True)
    metadata = trafilatura.extract_metadata(html)
    return (metadata.title if metadata else None), text or whole_page(html)


def _from_html(source: str, html: str, name: str) -> Document:
    title, text = main_content(html, source if source.startswith("http") else None)
    return Document(source, text, ".md", name, title)


def _read_url(url: str) -> Document:
    response = fetch(url)
    content_type, _, params = response.headers.get("Content-Type", "").partition(";")
    charset = re.search(r"charset=([\w-]+)", params)
    text = response.data.decode(charset[1] if charset else "utf-8", errors="replace")
    path = Path(urlparse(url).path)
    name = path.stem or urlparse(url).netloc
    if content_type.strip() in ("text/html", "application/xhtml+xml"):
        return _from_html(url, text, name)
    if content_type.startswith("text/"):  # e.g. a raw file from GitHub: split it by its extension
        return Document(url, text, path.suffix.lower() or ".txt", name)
    raise ValueError(f"{url}: {content_type or 'unknown content type'} is not supported (HTML or text only)")


def _read_file(path: Path) -> Document:
    text = path.read_text()
    if path.suffix.lower() in HTML:
        return _from_html(str(path), text, path.stem)
    return Document(str(path), text, path.suffix.lower(), path.stem)


def read(source: str) -> list[Document]:
    """The documents behind one source: a file, a folder, an http(s) URL, or "-" for stdin."""
    if source == "-":
        return [Document("-", sys.stdin.read(), ".md", "stdin")]
    if re.match(r"https?://", source):
        return [_read_url(source)]
    path = Path(source)
    if not path.is_dir():
        return [_read_file(path)]
    files = [p for p in sorted(path.rglob("*")) if p.is_file() and p.suffix.lower() in FOLDER_SUFFIXES
             and not any(part.startswith(".") for part in p.relative_to(path).parts)]
    if not files:
        raise ValueError(f"{source}: no {', '.join(sorted(FOLDER_SUFFIXES))} files in this folder")
    return [_read_file(p) for p in files]


def read_all(sources: list[str]) -> list[Document]:
    return [doc for source in sources for doc in read(source)]
