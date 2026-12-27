"""The files a user gets for a finished model, and the results card that shows them (docs/agent/cards/review.md#deliver).

The schematics are drawn before the final numbers exist, so their title blocks hold placeholders. `deliver` fills in the
work time of `metrics.md` and the buildability of the final review while it exports the drawn sheets, which is quick;
drawing them again would not be.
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

from . import buildability
from .common import ROOT, atomic_write, tool_path
from .external import cad_source, leocad_parts, prepare_glb, restore_bom_names
from .finalize import filename_problems
from .instructions import estimate
from .schematics import header, schematics

SHEETS = {'overview': 'overview', 'cuts': 'cuts', 'plans': 'plans', 'submodels': 'submodels',
          'compare': 'design against build', 'compare-floors': 'floors against build'}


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


def drawn_sheets(model, library, measured, timeout):
    """(the .hgl of every sheet, the usual ones first; errors by sheet name). Missing and outdated sheets are drawn."""
    folder = model.parent / 'schematics'
    drawn_from = [model, *([model.parent / 'final-review/review.json'] if measured and measured['misplaced'] else [])]

    def outdated(script):
        plot = script.with_suffix('.hgl')
        return not plot.exists() or plot.stat().st_mtime < max(path.stat().st_mtime for path in [script, *drawn_from])

    def scripts():
        return [path for path in folder.glob('*.py') if not path.name.startswith('_')]

    errors = {}
    if not scripts() or any(map(outdated, scripts())):
        report, _ = schematics(model, library, timeout=timeout)
        errors = {Path(sheet['source']).stem: sheet['error'] for sheet in report['sheets'] if 'error' in sheet}
    return sorted((path.with_suffix('.hgl') for path in scripts() if path.stem not in errors),
                  key=lambda path: (list(SHEETS).index(path.stem) if path.stem in SHEETS else len(SHEETS), path.stem)), errors


def title_block_values(work, measured):
    """What stands in a drawn sheet for each placeholder of data/schematics/_model.py."""
    values = {'--:--': hours_and_minutes(work), '-- OF --': 'NOT CHECKED', '--%': 'NOT CHECKED'}
    if measured:
        values['-- OF --'] = f"{measured['misplaced']} OF {measured['parts']} ({buildability.percent(measured['misplaced_percent'])})"
        values['--%'] = buildability.percent(measured['buildable_percent'])
    return {f'LB{placeholder}\x03'.encode(): f'LB{value}\x03'.encode() for placeholder, value in values.items()}


def export_schematics(model, library, work, measured, timeout):
    """(PNG images, vector PDF, errors by sheet name) of the sheets, with their title blocks filled in."""
    plots, errors = drawn_sheets(model, library, measured, timeout)
    if not plots:
        raise ValueError(f'no sheet could be drawn: {errors}')
    title, author, _ = header(model)
    target = model.parent / 'schematics' / f'{model.stem}-schematics.pdf'
    with TemporaryDirectory(prefix='.deliver-', dir=model.parent) as temp:
        def convert(plot):
            drawing = plot.read_bytes()
            for placeholder, value in title_block_values(work, measured).items():
                drawing = drawing.replace(placeholder, value)
            filled = Path(temp) / plot.name
            filled.write_bytes(drawing)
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


def final_review(model):
    """(buildability, what the user should know) from the final review of this very file."""
    path = model.parent / 'final-review/review.json'
    if not path.is_file():
        return None, 'The model has no final review'
    report = json.loads(path.read_text(encoding='utf-8'))
    if report.get('model_sha256') != hashlib.sha256(model.read_bytes()).hexdigest():
        return None, 'The final review is of an older version of the model'
    measured = report.get('buildability')
    if report.get('final_review_passed'):
        return measured, None
    flaws = f': estimated buildability {buildability.summary(measured)}. The metrics list them' if measured and measured['misplaced'] else ''
    return measured, f'The model did not pass its final review{flaws}'


def write_buildability(metrics, measured):
    """Write the buildability to metrics.md, in place of an earlier one: a line below the two times, a section at the end."""
    text = metrics.read_text(encoding='utf-8')
    text = re.sub(rf'^## (?:Estimated b|B)uildability\n.*?{re.escape(buildability.LIMITS)}\n?', '', text, flags=re.M | re.S)
    text = re.sub(r'^\*\*(?:Estimated b|B)uildability:\*\*.*\n', '', text, flags=re.M).rstrip('\n') + '\n'
    times = max(match.end() for match in re.finditer(r'^\W*(?:work|waiting) time\b.*\n', text, re.M | re.I))
    line = f"**Estimated buildability:** {buildability.summary(measured) if measured else 'not checked'}\n"
    atomic_write(metrics, f'{text[:times]}{line}{text[times:]}\n{buildability.section(measured)}')


def link(path, name=None):
    """A Markdown link that works from the repository root, where agents and editors run."""
    target = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
    return f'[{name or path.name}]({quote(target.as_posix())})'


def manual_path(model):
    return model.with_name(f'{model.stem}-instructions.pdf')


def manual_row(model):
    """The row of the results card for the building manual, which is made only when the user asks for it."""
    return f'| 📖 **Building manual** | {link(manual_path(model))} |'


def with_manual(card, model):
    """The card with the building manual of this version of the model or, below it, an offer to make one."""
    manual = manual_path(model)
    if manual.is_file() and manual.stat().st_mtime >= model.stat().st_mtime:
        return f'{card}\n{manual_row(model)}'
    return f'{card}\n\nAsk me for the building manual if you want one, it will take {estimate(model.read_text(encoding="utf-8-sig"))}.'


def results_card(title, model, files, work, waiting, measured):
    """The Markdown table for the user. A file that could not be made is named as such."""
    images, document, _ = files['schematics'] or ([], None, {})
    show = lambda path: link(path) if path else 'could not be made'
    rows = [('🧱 **Model**', f'LDraw: {link(model)}'), ('', f"Blender-compatible: {show(files['glb'])}"),
            ('📐 **Schematics**', 'Images: ' + (' · '.join(link(i, SHEETS.get(i.stem, i.stem)) for i in images) or show(None))),
            ('', f'Document: {show(document)}'),
            ('⏱️ **Metrics**', link(model.parent / 'metrics.md')), ('', f'Work time: **{work}**'), ('', f'Waiting time: {waiting}'),
            ('', 'Estimated buildability: ' + (re.sub('^[^ ,]+', r'**\g<0>**', buildability.summary(measured)) if measured else 'not checked')),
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
    measured, problem = final_review(model)
    write_buildability(model.parent / 'metrics.md', measured)
    files, failed = {}, []
    with ThreadPoolExecutor(3) as pool:
        jobs = {'glb': pool.submit(lambda: Path(prepare_glb(model, library, model.with_suffix('.glb'), parts, timeout=timeout)['output'])),
                'csv': pool.submit(rebrickable, model, library, timeout),
                'schematics': pool.submit(export_schematics, model, library, work, measured, timeout)}
        for name, job in jobs.items():
            try:
                files[name] = job.result()
            except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
                files[name] = None
                detail = (getattr(error, 'stderr', None) or str(error)).strip()
                failed.append(f'{name} could not be made: {detail[-600:]}')
    if files['schematics']:
        failed += [f'The sheet "{SHEETS.get(name, name)}" could not be drawn: {error}' for name, error in files['schematics'][2].items()]
    card = with_manual(results_card(header(model)[0], model, files, work, waiting, measured), model)
    return dict(checks_passed=not failed, card=card, problems=[*failed, *filter(None, [problem])]), int(bool(failed))
