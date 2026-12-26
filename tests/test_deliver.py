"""`deliver` makes exactly the files of the results card, and prints the card."""
import csv
import hashlib
import json

import pymupdf
import pytest

from ldraw_tools import deliver, schematics

MATRIX = '1 0 0 0 1 0 0 0 1'
TIMES = '**Work time:** 1343 s (00:22:23)\n**Waiting time:** 180 s (00:03:00) for plan approval\n'
X2CAD = '''#!/bin/sh
in=$2; out=$4
if grep -q broken "$in"; then echo "NameError: broken" >&2; exit 1; fi
case $1 in
  draw) printf 'LB--:--\\003' > "$out"; echo preview > "${out%.*}.png" ;;
  to-img) cp "$in" "$out" ;;
  to-svg) echo '<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm"><path d="M0 0L9 9" stroke="red"/></svg>' > "$out" ;;
esac
'''


@pytest.fixture
def task(tmp_path, monkeypatch):
    """A finished model whose converters are fakes: only what `deliver` does itself is real."""
    model = tmp_path / 'ai-tiny-tower.mpd'
    model.write_text(f'0 FILE tower.ldr\n0 [AI-GENERATED] Tiny | Tower\n0 Name: tower.ldr\n0 Author: Claude\n1 4 0 -24 0 {MATRIX} 3001.dat\n')
    (tmp_path / 'metrics.md').write_text(TIMES)
    (tmp_path / 'final-review').mkdir()
    (tmp_path / 'final-review/review.json').write_text(json.dumps(
        dict(final_review_passed=True, model_sha256=hashlib.sha256(model.read_bytes()).hexdigest())))
    tool = tmp_path / 'x2cad'
    tool.write_text(X2CAD)
    tool.chmod(0o755)

    def glb(source, library, output, parts, timeout):
        output.write_text('glTF')
        return dict(output=str(output))

    def parts_list(source, library, target, timeout):
        target.write_text('Part Name,Color,Quantity,Part ID,Color Code\nBrick 2 x 4,Red,1,3001,4\n')
        return target

    for module in deliver, schematics:
        monkeypatch.setattr(module, 'tool_path', lambda name: str(tool))
    monkeypatch.setattr(deliver, 'prepare_glb', glb)
    monkeypatch.setattr(deliver, 'leocad_parts', parts_list)
    monkeypatch.setattr(deliver, 'cad_source', lambda model, library, temp: (model, library, {}))
    return model


def test_the_card_links_every_file_and_nothing_else_is_made(task):
    before = {path.name for path in task.parent.iterdir()}
    report, status = deliver.deliver(task, '/library', None)
    folder, sheets = task.parent, task.parent / 'schematics'
    assert status == 0 and report['checks_passed'] and report['problems'] == []
    assert {path.name for path in folder.iterdir()} - before == {'ai-tiny-tower.glb', 'ai-tiny-tower-rebrickable.csv', 'schematics'}
    assert {path.name for path in sheets.iterdir() if path.suffix in ('.png', '.pdf')} == {
        'overview.png', 'cuts.png', 'plans.png', 'ai-tiny-tower-schematics.pdf'}
    assert report['card'] == f'''| 🎁 **Your files** | **Tiny / Tower** |
| --- | --- |
| 🧱 **Model** | LDraw: [ai-tiny-tower.mpd]({folder}/ai-tiny-tower.mpd) |
|  | Blender-compatible: [ai-tiny-tower.glb]({folder}/ai-tiny-tower.glb) |
| 📐 **Schematics** | Images: [overview]({sheets}/overview.png) · [cuts]({sheets}/cuts.png) · [plans]({sheets}/plans.png) |
|  | Document: [ai-tiny-tower-schematics.pdf]({sheets}/ai-tiny-tower-schematics.pdf) |
| ⏱️ **Metrics** | [metrics.md]({folder}/metrics.md) |
|  | Work time: **00:22:23** |
|  | Waiting time: 00:03:00 for plan approval |
| 🧩 **Rebrickable parts list** | [ai-tiny-tower-rebrickable.csv]({folder}/ai-tiny-tower-rebrickable.csv) |'''
    part, = csv.DictReader((folder / 'ai-tiny-tower-rebrickable.csv').open())
    assert (part['Part'], part['Color'], part['Quantity']) == ('3001', '4', '1')
    # The sheets are drawn before the work ends, so the time is filled in here.
    assert (sheets / 'overview.png').read_bytes() == b'LB00:22\x03'
    with pymupdf.open(sheets / 'ai-tiny-tower-schematics.pdf') as document:
        assert [entry[1] for entry in document.get_toc()] == ['Overview', 'Cuts', 'Plans']
        assert not any(page.get_images() for page in document) and all(page.get_drawings() for page in document)


def test_a_failure_is_named_and_does_not_hold_back_the_other_files(task, monkeypatch):
    def fails(*args, **options):
        raise ValueError('GLB conversion failed')

    monkeypatch.setattr(deliver, 'prepare_glb', fails)
    deliver.deliver(task, '/library', None)
    (task.parent / 'schematics/gate.py').write_text('broken\n')
    task.write_text(task.read_text() + '0 // changed after its review\n')
    report, status = deliver.deliver(task, '/library', None)
    assert status == 1 and 'Blender-compatible: could not be made' in report['card']
    assert '[overview]' in report['card'] and 'gate' not in report['card'] and '-rebrickable.csv)' in report['card']
    glb, sheet, review = report['problems']
    assert 'GLB conversion failed' in glb and 'NameError: broken' in sheet and 'older version' in review
    # Without both times there is nothing to fill in, and the error shows the lines to add.
    (task.parent / 'metrics.md').write_text('# Metrics\nWork time: a while\n')
    with pytest.raises(ValueError, match=r'\*\*Work time:\*\* 1343 s \(00:22:23\)\n\*\*Waiting time:\*\*'):
        deliver.deliver(task, '/library', None)
    assert deliver.hours_and_minutes('00:59:45') == '01:00' and deliver.hours_and_minutes('00:00:20') == '00:01'
