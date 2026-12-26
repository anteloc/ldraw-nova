"""Schematics: x2cad drawing scripts and their PNG images, of a design before it is built or of a finished model.

The scripts in `data/schematics/` are starting points. Those of a model, in its `schematics/` folder, read the
parts from the MPD, so a redraw follows the model. Those of a design, in `design/`, hold its shapes and sizes.
An agent edits them or adds its own: every `*.py` in the folder is a sheet, except names that start with `_`,
and an existing one is never overwritten.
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
        text = text.replace('build = from_corner(MODEL)', f'build = from_corner(MODEL, name="{section}")').replace('"OVERVIEW"', '"SUBMODEL"')
        title = f'{section} of {title}'
    for placeholder, path in ('"../ai-NAME.mpd"', model), ('"../design"', model.parent / 'design'):
        text = text.replace(placeholder, f'"{Path(os.path.relpath(path, outdir)).as_posix()}"')
    return (text.replace('ai-NAME.mpd', model.name).replace('AI-TITLE', plain(title, 48))
            .replace('AI-CREDIT', plain(f'{model.name}, by {author}', 110)))


def defines(folder, name):
    """Whether a design has this variable: `build`, a list of LEGO parts, or `PANELS`, shapes drawn without parts."""
    design = folder / 'design.py'
    return design.exists() and bool(re.search(rf'^{name}\s*=', design.read_text(encoding='utf-8'), re.M))


def start_design(folder, floors, details):
    """Write the missing scripts of a design: a draft in LEGO parts, or with `floors` or `details` one without parts."""
    if details and defines(folder, 'build'):
        raise ValueError('--details is for designs without parts; edit design.py, or add a script for one more sheet')
    wanted = {'design.py': 'lego.py'}
    if floors or details or defines(folder, 'PANELS'):
        wanted = {'_sheet.py': '_sheet.py', 'design.py': 'building.py' if floors else 'design.py'}
    if details:
        wanted |= {name: name for name in ('features.py', *(['floors.py'] if floors else []))}
    folder.mkdir(parents=True, exist_ok=True)
    created = [folder / name for name in wanted if not (folder / name).exists()]
    for target in created:
        target.write_text((TEMPLATES / 'design' / wanted[target.name]).read_text(encoding='utf-8'), encoding='utf-8')
    return [str(target) for target in created if not target.name.startswith('_')]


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


def draw_folder(folder, library, timeout):
    """Draw every sheet of a folder; (reports, all drawn)."""
    tool = tool_path('x2cad')
    if not tool:
        raise ValueError('x2cad is missing. Install it with ./setup.sh.')
    scripts = sorted(path for path in folder.glob('*.py') if not path.name.startswith('_'))
    with ThreadPoolExecutor(3) as pool:
        sheets = list(pool.map(lambda source: draw(source, tool, library, timeout), scripts))
    return sheets, not any('error' in sheet for sheet in sheets)


def schematics(source, library, *, outdir=None, sections=(), floors=False, details=False, timeout=600):
    """Draw a design folder or a built model, after writing the scripts it lacks; (report, exit status)."""
    source = Path(source).expanduser().resolve()
    if source.is_dir() or not source.suffix:
        if models := sorted(source.glob('*.mpd')):
            raise ValueError(f'{source.name}/ holds a model: name the file ({models[0].name}) or a design folder of its own')
        if outdir or sections:
            raise ValueError('--outdir and --section are for models; a design is drawn in its own folder')
        created = start_design(source, floors, details)
        sheets, passed = draw_folder(source, library, timeout)
        return dict(checks_passed=passed, output=str(source), created=created, sheets=sheets,
                    next='Fix the scripts named under error and rerun' if not passed
                    else 'Replace the example in design.py with a quick draft of your subject and rerun' if str(source / 'design.py') in created
                    else 'Open every image, compare it with the brief and fix design.py' if (source / 'features.py').exists()
                    else 'Open the image, fix only what is obvious and quick, then stop and show it. '
                         'Redraw it with what the user asks for until they approve it'), 0 if passed else 1
    model = source
    if model.suffix.lower() not in {'.mpd', '.ldr'}:
        raise ValueError('Schematics are drawn from a built .mpd or .ldr model, or from a design folder')
    title, author, submodels = header(model)
    if unknown := [s for s in sections if s not in submodels]:
        raise ValueError(f"No submodel {', '.join(unknown)} in {model.name}. It has: {', '.join(submodels) or 'none'}")
    outdir = Path(outdir).expanduser().resolve() if outdir else model.parent / 'schematics'
    outdir.mkdir(parents=True, exist_ok=True)
    wanted = {re.sub(r'[^\w.-]+', '-', Path(s).stem): ('overview', s) for s in sections}
    if not sections:
        wanted = {name: (name, None) for name in ('overview', 'cuts', 'plans', *(['submodels'] if submodels else []))}
        design = model.parent / 'design'
        if defines(design, 'build'):
            wanted['compare'] = ('compare_lego', None)
        elif defines(design, 'PANELS'):
            wanted['compare'] = ('compare', None)
            if (design / 'floors.py').exists():
                wanted['compare-floors'] = ('compare', None)
    created = []
    if not (outdir / '_model.py').exists():
        (outdir / '_model.py').write_text((TEMPLATES / '_model.py').read_text(encoding='utf-8'), encoding='utf-8')
    for name, (template, section) in wanted.items():
        target = outdir / f'{name}.py'
        if not target.exists():
            text = script(template, model, outdir, title, author, section)
            if name == 'compare-floors':
                text = text.replace('CUTS = False', 'CUTS = True').replace('"DESIGN AGAINST BUILD"', '"DESIGN VS BUILD, FLOORS"')
            target.write_text(text, encoding='utf-8')
            created.append(str(target))
    sheets, passed = draw_folder(outdir, library, timeout)
    return dict(checks_passed=passed, model=str(model), output=str(outdir), created=created, sheets=sheets,
                next='Open every image; edit a script and rerun to change its sheet' if passed
                else 'Fix the scripts named under error and rerun'), 0 if passed else 1
