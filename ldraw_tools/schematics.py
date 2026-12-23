"""Schematics of a finished model: x2cad drawing scripts in its `schematics/` folder, and their PNG images.

The scripts in `data/schematics/` are starting points. They read the parts from the MPD, so a redraw
follows the model. An agent edits them or adds its own: every `*.py` in the folder is a sheet, and an
existing one is never overwritten.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import re
import subprocess
import textwrap
import time

from .common import DATA, tool_path
from .finalize import MARKER

TEMPLATES = DATA / 'schematics'


def header(model):
    """(title, author, submodel names) from an MPD's own lines."""
    lines = Path(model).read_text(encoding='utf-8', errors='replace').splitlines()
    names = [line.split(maxsplit=2)[2].strip() for line in lines if line.startswith('0 FILE ')]
    title = next((line[2:] for line in lines if line.startswith('0 ') and not line.startswith('0 FILE ')), '')
    author = next((line[9:].strip() for line in lines if line.startswith('0 Author:')), 'unknown')
    return title.replace(MARKER, '').strip() or Path(model).stem, author, [n for n in names[1:] if not n.lower().endswith('.dat')]


def script(template, model, outdir, title, author, section=None):
    """A template with this model's names in it, ready to draw on its own."""
    plain = lambda text, width: textwrap.shorten(text.replace('\\', '/').replace('"', "'"), width, placeholder='...')
    text = (TEMPLATES / f'{template}.py').read_text()
    if section:
        text = text.replace('build = b.model(MODEL)', f'build = b.model(MODEL, name="{section}")').replace('"OVERVIEW"', '"SUBMODEL"')
        title = f'{section} of {title}'
    text = text.replace('"../ai-NAME.mpd"', f'"{Path(os.path.relpath(model, outdir)).as_posix()}"')
    return (text.replace('ai-NAME.mpd', model.name).replace('AI-TITLE', plain(title, 48))
            .replace('AI-CREDIT', plain(f'{model.name}, by {author}', 110)))


def draw(source, tool, library, timeout):
    """Draw one script with x2cad. Its .hgl stays: x2cad lists, enlarges and compares the named sections in it."""
    plot, image = source.with_suffix('.hgl'), source.with_suffix('.png')
    env = dict(os.environ, LDRAWDIR=str(library), PYTHONDONTWRITEBYTECODE='1')
    started, printed = time.monotonic(), ''
    for command in (['draw', source, '-o', plot], ['to-img', plot, '-o', image]):
        try:
            result = subprocess.run([tool, *map(str, command)], env=env, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return dict(source=str(source), error=f'Not drawn within {timeout} s: raise --timeout, or draw fewer views')
        printed += result.stdout
        if result.returncode:
            return dict(source=str(source), error='\n'.join(result.stderr.strip().splitlines()[-4:]))
    source.with_name(f'{source.stem}-grid.png').unlink(missing_ok=True)
    return dict(source=str(source), image=str(image), seconds=round(time.monotonic() - started, 1),
                warnings=re.findall(r'^WARNING: (.*)', printed, re.M), changes=re.findall(r'^sections: (.*)', printed, re.M))


def schematics(model, library, *, outdir=None, sections=(), timeout=600):
    """Write the missing drawing scripts of a model and draw every script in the folder; (report, exit status)."""
    model = Path(model).expanduser().resolve()
    if model.suffix.lower() not in {'.mpd', '.ldr'}:
        raise ValueError('Schematics are drawn from a built .mpd or .ldr model')
    tool = tool_path('x2cad')
    if not tool:
        raise ValueError('x2cad is missing. Install it with ./setup.sh.')
    title, author, submodels = header(model)
    if unknown := [s for s in sections if s not in submodels]:
        raise ValueError(f"No submodel {', '.join(unknown)} in {model.name}. It has: {', '.join(submodels) or 'none'}")
    outdir = Path(outdir).expanduser().resolve() if outdir else model.parent / 'schematics'
    outdir.mkdir(parents=True, exist_ok=True)
    wanted = {re.sub(r'[^\w.-]+', '-', Path(s).stem): ('overview', s) for s in sections}
    if not sections:
        wanted = {name: (name, None) for name in ('overview', 'cuts', 'plans', *(['submodels'] if submodels else []))}
    created = []
    for name, (template, section) in wanted.items():
        target = outdir / f'{name}.py'
        if not target.exists():
            target.write_text(script(template, model, outdir, title, author, section), encoding='utf-8')
            created.append(str(target))
    with ThreadPoolExecutor(3) as pool:
        sheets = list(pool.map(lambda source: draw(source, tool, library, timeout), sorted(outdir.glob('*.py'))))
    passed = not any('error' in sheet for sheet in sheets)
    return dict(checks_passed=passed, model=str(model), output=str(outdir), created=created, sheets=sheets,
                next='Open every image; edit a script and rerun to change its sheet' if passed
                else 'Fix the scripts named under error and rerun'), 0 if passed else 1
