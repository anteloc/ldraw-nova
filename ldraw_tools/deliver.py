"""The files a user gets for a finished model, and the results card that shows them (docs/agent/cards/review.md#deliver).

The schematics are drawn before the work ends, so their title block says `--:--` for the work time. `deliver` fills
in the time of `metrics.md` while it exports the drawn sheets, which is quick; drawing them again would not be.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import quote

import pymupdf

from .common import ROOT, tool_path
from .external import cad_source, leocad_parts, prepare_glb, restore_bom_names
from .finalize import filename_problems
from .schematics import header, schematics

SHEETS = {'overview': 'overview', 'cuts': 'cuts', 'plans': 'plans', 'submodels': 'submodels',
          'compare': 'design against build', 'compare-floors': 'floors against build'}
NO_TIME = b'LB--:--\x03'  # The label for WORK_TIME of data/schematics/_model.py in a drawn sheet


def read_times(metrics):
    """(work time, waiting time with its reasons) from the two fixed lines of metrics.md."""
    text = metrics.read_text(encoding='utf-8') if metrics.is_file() else ''
    work, waiting = (re.search(rf'^\W*{name} time\b.*?(\d\d+:[0-5]\d:[0-5]\d)\)?[ \t]*(.*)$', text, re.M | re.I)
                     for name in ('work', 'waiting'))
    if not work or not waiting:
        raise ValueError(f'{metrics} must give both times, each on a line like these:\n'
                         '**Work time:** 1343 s (00:22:23)\n**Waiting time:** 180 s (00:03:00) for plan and design approval')
    return work[1], ' '.join(waiting.groups()).strip(' .')


def hours_and_minutes(time):
    hours, minutes, seconds = map(int, time.split(':'))
    total = max(1, round((hours * 3600 + minutes * 60 + seconds) / 60))
    return f'{total // 60:02}:{total % 60:02}'


def drawn_sheets(model, library, timeout):
    """(the .hgl of every sheet, the usual ones first; errors by sheet name). Missing and outdated sheets are drawn."""
    folder = model.parent / 'schematics'

    def outdated(script):
        plot = script.with_suffix('.hgl')
        return not plot.exists() or plot.stat().st_mtime < max(script.stat().st_mtime, model.stat().st_mtime)

    def scripts():
        return [path for path in folder.glob('*.py') if not path.name.startswith('_')]

    errors = {}
    if not scripts() or any(map(outdated, scripts())):
        report, _ = schematics(model, library, timeout=timeout)
        errors = {Path(sheet['source']).stem: sheet['error'] for sheet in report['sheets'] if 'error' in sheet}
    return sorted((path.with_suffix('.hgl') for path in scripts() if path.stem not in errors),
                  key=lambda path: (list(SHEETS).index(path.stem) if path.stem in SHEETS else len(SHEETS), path.stem)), errors


def export_schematics(model, library, work, timeout):
    """(PNG images, vector PDF, errors by sheet name) of the sheets, with the work time in their title blocks."""
    plots, errors = drawn_sheets(model, library, timeout)
    if not plots:
        raise ValueError(f'no sheet could be drawn: {errors}')
    title, author, _ = header(model)
    target = model.parent / 'schematics' / f'{model.stem}-schematics.pdf'
    with TemporaryDirectory(prefix='.deliver-', dir=model.parent) as temp:
        def convert(plot):
            filled = Path(temp) / plot.name
            filled.write_bytes(plot.read_bytes().replace(NO_TIME, f'LB{hours_and_minutes(work)}\x03'.encode()))
            for command, output in ('to-img', plot.with_suffix('.png')), ('to-svg', filled.with_suffix('.svg')):
                subprocess.run([tool_path('x2cad'), command, str(filled), '-o', str(output)],
                               check=True, capture_output=True, text=True, timeout=timeout)
            return filled.with_suffix('.svg')

        with ThreadPoolExecutor(3) as pool:
            pages = list(pool.map(convert, plots))
        with pymupdf.open() as document:
            for page in pages:
                with pymupdf.open(page) as drawing, pymupdf.open('pdf', drawing.convert_to_pdf()) as sheet:
                    document.insert_pdf(sheet)
            document.set_metadata(dict(title=f'{title}: schematics', author=author))
            document.set_toc([[1, SHEETS.get(page.stem, page.stem).capitalize(), number] for number, page in enumerate(pages, 1)])
            document.save(target, garbage=3, deflate=True)
    return [plot.with_suffix('.png') for plot in plots], target, errors


def rebrickable(model, library, timeout):
    """LeoCAD's parts list, in the format that Rebrickable imports."""
    target = model.with_name(f'{model.stem}-rebrickable.csv')
    with TemporaryDirectory(prefix='.deliver-', dir=model.parent) as temp:
        source, prepared, names = cad_source(model, library, temp)
        listed = leocad_parts(source, prepared, Path(temp) / 'parts.csv', timeout=timeout)
        restore_bom_names(listed, names)
        subprocess.run([sys.executable, str(ROOT / 'scripts/rebrickable_csv.py'), str(listed), str(target)],
                       check=True, capture_output=True, text=True, timeout=timeout)
    return target


def review_problem(model):
    """What the user should know about the final review, if it is not a pass of this very file."""
    path = model.parent / 'final-review/review.json'
    if not path.is_file():
        return 'The model has no final review'
    report = json.loads(path.read_text(encoding='utf-8'))
    if report.get('model_sha256') != hashlib.sha256(model.read_bytes()).hexdigest():
        return 'The final review is of an older version of the model'
    return None if report.get('final_review_passed') else 'The model did not pass its final review'


def link(path, name=None):
    """A Markdown link that works from the repository root, where agents and editors run."""
    target = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
    return f'[{name or path.name}]({quote(target.as_posix())})'


def results_card(title, model, files, work, waiting):
    """The Markdown table for the user. A file that could not be made is named as such."""
    images, document, _ = files['schematics'] or ([], None, {})
    show = lambda path: link(path) if path else 'could not be made'
    rows = [('🧱 **Model**', f'LDraw: {link(model)}'), ('', f"Blender-compatible: {show(files['glb'])}"),
            ('📐 **Schematics**', 'Images: ' + (' · '.join(link(i, SHEETS.get(i.stem, i.stem)) for i in images) or show(None))),
            ('', f'Document: {show(document)}'),
            ('⏱️ **Metrics**', link(model.parent / 'metrics.md')), ('', f'Work time: **{work}**'), ('', f'Waiting time: {waiting}'),
            ('🧩 **Rebrickable parts list**', show(files['csv']))]
    clean = lambda text: text.replace('|', '/')
    return '\n'.join(f'| {left} | {right} |' for left, right in
                     [('🎁 **Your files**', f'**{clean(title)}**'), ('---', '---'), *((left, clean(right)) for left, right in rows)])


def deliver(model, library, parts, *, timeout=600):
    """Make every file of the results card; (report, exit status). One that fails does not stop the others."""
    model = Path(os.path.abspath(Path(model).expanduser()))
    if not model.is_file():
        raise ValueError(f'No model {model}')
    if problems := filename_problems(model.name):
        raise ValueError(' '.join(problems))
    work, waiting = read_times(model.parent / 'metrics.md')
    files, failed = {}, []
    with ThreadPoolExecutor(3) as pool:
        jobs = {'glb': pool.submit(lambda: Path(prepare_glb(model, library, model.with_suffix('.glb'), parts, timeout=timeout)['output'])),
                'csv': pool.submit(rebrickable, model, library, timeout),
                'schematics': pool.submit(export_schematics, model, library, work, timeout)}
        for name, job in jobs.items():
            try:
                files[name] = job.result()
            except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
                files[name] = None
                detail = (getattr(error, 'stderr', None) or str(error)).strip()
                failed.append(f'{name} could not be made: {detail[-600:]}')
    if files['schematics']:
        failed += [f'The sheet "{SHEETS.get(name, name)}" could not be drawn: {error}' for name, error in files['schematics'][2].items()]
    problems = [*failed, *filter(None, [review_problem(model)])]
    return dict(checks_passed=not failed, card=results_card(header(model)[0], model, files, work, waiting), problems=problems), int(bool(failed))
