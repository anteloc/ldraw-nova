"""`schematics` draws a design before there is a model, and a finished model, as x2cad scripts and PNG images."""
import hashlib
import json
import struct

import pytest

from ldraw_tools import schematics
from ldraw_tools.common import library_path, tool_path

MATRIX = '1 0 0 0 1 0 0 0 1'


def model(tmp_path, *submodels, title='[AI-GENERATED] Tiny "Tower"'):
    lines = ['0 FILE tower.ldr', f'0 {title}', '0 Name: tower.ldr', '0 Author: Claude Opus 5.5', f'1 4 0 -24 0 {MATRIX} 3001.dat']
    lines += [f'1 14 0 {-48 - 24 * i} 0 {MATRIX} {name}' for i, name in enumerate(submodels)]
    for name in submodels:
        lines += ['0 NOFILE', f'0 FILE {name}', '0 Part of the tower', f'1 16 0 0 0 {MATRIX} 3003.dat']
    path = tmp_path / 'ai-tiny-tower.mpd'
    path.write_text('\r\n'.join(lines) + '\r\n')
    return path


@pytest.fixture
def fake_x2cad(tmp_path, monkeypatch):
    """Writes the files x2cad would, and fails on a script that says `broken`."""
    tool = tmp_path / 'bin/x2cad'
    tool.parent.mkdir()
    tool.write_text('''#!/bin/sh
in=$2; out=$4; base=${out%.*}
if grep -q broken "$in"; then echo "NameError: broken" >&2; exit 1; fi
case $1 in
  draw) echo hpgl > "$out"; echo preview > "$base.png"; echo grid > "$base-grid.png"; echo "$LDRAWDIR" > "$base.env"
        echo "WARNING: text overlaps" ;;
  to-img) echo image > "$out" ;;
esac
''')
    tool.chmod(0o755)
    monkeypatch.setattr(schematics, 'tool_path', lambda name: str(tool))


def test_every_sheet_gets_a_script_and_an_image(tmp_path, fake_x2cad):
    report, status = schematics.schematics(model(tmp_path, 'top.ldr'), '/library')
    folder = tmp_path / 'schematics'
    assert status == 0 and report['checks_passed']
    assert [sheet['image'] for sheet in report['sheets']] == [str(folder / f'{n}.png') for n in ('cuts', 'overview', 'plans', 'submodels')]
    assert (folder / 'overview.png').read_text() == 'image\n'  # to-img, not the preview
    assert (folder / 'overview.env').read_text() == '/library\n'
    assert not list(folder.glob('*-grid.png'))
    source = (folder / 'overview.py').read_text()
    assert '"../ai-tiny-tower.mpd"' in source and "Tiny 'Tower'" in source and 'Claude Opus 5.5' in source
    assert not any(word in source for word in ('AI-TITLE', 'AI-CREDIT', 'ai-NAME', '[AI-GENERATED]'))
    assert report['sheets'][0]['warnings'] == ['text overlaps']


def test_edited_and_added_scripts_are_drawn_and_never_overwritten(tmp_path, fake_x2cad):
    path = model(tmp_path)
    report, _ = schematics.schematics(path, '/library')
    assert not (tmp_path / 'schematics/submodels.py').exists() and len(report['sheets']) == 3  # It has no submodels
    (tmp_path / 'schematics/overview.py').write_text('# my own overview\n')
    (tmp_path / 'schematics/gate.py').write_text('# an extra sheet\n')
    report, _ = schematics.schematics(path, '/library')
    assert (tmp_path / 'schematics/overview.py').read_text() == '# my own overview\n'
    assert report['created'] == [] and (tmp_path / 'schematics/gate.png').exists()
    # A broken script is named and the others are drawn.
    (tmp_path / 'schematics/gate.py').write_text('broken\n')
    report, status = schematics.schematics(path, '/library')
    assert status == 1 and not report['checks_passed']
    failed, = [sheet for sheet in report['sheets'] if 'error' in sheet]
    assert failed['source'].endswith('gate.py') and 'NameError: broken' in failed['error']


def test_a_section_gets_its_own_sheet(tmp_path, fake_x2cad):
    path = model(tmp_path, 'top.ldr')
    report, _ = schematics.schematics(path, '/library', sections=['top.ldr'], outdir=tmp_path / 'study')
    assert [sheet['image'] for sheet in report['sheets']] == [str(tmp_path / 'study/top.png')]
    assert 'SUBMODEL = "top.ldr"' in (tmp_path / 'study/top.py').read_text()
    with pytest.raises(ValueError, match='top.ldr'):
        schematics.schematics(path, '/library', sections=['missing.ldr'])


def names(report):
    return [sheet['image'].rsplit('/', 1)[1] for sheet in report['sheets']]


def test_a_design_starts_with_a_draft_in_lego_parts(tmp_path, fake_x2cad):
    folder = tmp_path / 'design'
    report, status = schematics.schematics(folder, '/library')
    assert status == 0 and names(report) == ['design.png'] and 'quick draft' in report['next']
    assert 'b.part(' in (folder / 'design.py').read_text() and not (folder / '_sheet.py').exists()
    report, _ = schematics.schematics(folder, '/library')
    assert 'stop and show it' in report['next']
    with pytest.raises(ValueError, match='without parts'):
        schematics.schematics(folder, '/library', details=True)


def test_a_design_without_parts_gets_its_details_on_request(tmp_path, fake_x2cad):
    folder = tmp_path / 'design'
    schematics.schematics(folder, '/library', details=True)
    assert (folder / '_sheet.py').exists()  # Shared helpers, not a sheet
    report, _ = schematics.schematics(folder, '/library', details=True)
    assert names(report) == ['design.png', 'features.png'] and 'every image' in report['next']
    report, _ = schematics.schematics(tmp_path / 'building', '/library', floors=True)
    assert names(report) == ['design.png'] and '"STAIRS"' in (tmp_path / 'building/design.py').read_text()
    report, _ = schematics.schematics(tmp_path / 'building', '/library', floors=True, details=True)
    assert names(report) == ['design.png', 'features.png', 'floors.png']
    # It is redrawn and never overwritten.
    (tmp_path / 'design/design.py').write_text('# my design\n')
    (tmp_path / 'design/detail.py').write_text('# one more sheet\n')
    report, _ = schematics.schematics(tmp_path / 'design', '/library')
    assert (tmp_path / 'design/design.py').read_text() == '# my design\n'
    assert report['created'] == [] and 'detail.png' in names(report)


def test_a_folder_that_holds_models_is_not_a_design(tmp_path, fake_x2cad):
    model(tmp_path)
    with pytest.raises(ValueError, match='ai-tiny-tower.mpd'):
        schematics.schematics(tmp_path, '/library')
    with pytest.raises(ValueError, match='.mpd or .ldr'):
        schematics.schematics(tmp_path / 'notes.txt', '/library')


def test_a_model_is_compared_with_the_design_beside_it(tmp_path, fake_x2cad):
    plain = tmp_path / 'without-parts'  # A design that has floor plans, but no LEGO parts
    plain.mkdir()
    schematics.schematics(plain / 'design', '/library', floors=True, details=True)
    report, _ = schematics.schematics(model(plain), '/library')
    assert {'compare.png', 'compare-floors.png'} <= set(names(report))
    assert 'import PALETTE, PANELS' in (plain / 'schematics/compare.py').read_text()
    path = model(tmp_path)
    report, _ = schematics.schematics(path, '/library')
    assert 'compare.png' not in names(report)
    schematics.schematics(tmp_path / 'design', '/library')
    report, _ = schematics.schematics(path, '/library')
    assert 'compare.png' in names(report) and 'compare-floors.png' not in names(report)
    source = (tmp_path / 'schematics/compare.py').read_text()
    assert '"../design"' in source and '"../ai-tiny-tower.mpd"' in source and 'import build' in source


def test_a_real_lego_design_is_drawn_and_compared(tmp_path):
    if not tool_path('x2cad'):
        pytest.skip('Requires x2cad from ./setup.sh')
    for source in tmp_path / 'design', model(tmp_path, 'top.ldr'):
        report, status = schematics.schematics(source, library_path())
        drawn = {sheet['source'].rsplit('/', 1)[1]: sheet['warnings'] for sheet in report['sheets']}
        assert status == 0 and drawn.get('compare.py' if source.suffix else 'design.py') == [], report
    drawing = (tmp_path / 'schematics/compare.hgl').read_text(errors='ignore')
    assert 'INITIAL DESIGN' in drawing and 'END RESULT' in drawing


def test_a_real_design_without_parts_is_drawn_and_compared(tmp_path):
    if not tool_path('x2cad'):
        pytest.skip('Requires x2cad from ./setup.sh')
    for details in False, True:  # The sketch, then the same shop with its details
        if details:
            example = schematics.TEMPLATES / 'design/building_details.py'
            (tmp_path / 'design/design.py').write_text(example.read_text())
        report, status = schematics.schematics(tmp_path / 'design', library_path(), floors=True, details=details)
        assert status == 0 and not any(sheet['warnings'] for sheet in report['sheets']), report
    with (tmp_path / 'design/design.py').open('a') as design:
        design.write('PANELS["DETAIL A"] = next(iter(PANELS.values()))\n')
    report, status = schematics.schematics(model(tmp_path, 'top.ldr'), library_path())  # Too low for the upper floor
    assert status == 0 and {'compare.png', 'compare-floors.png'} <= set(names(report)), report
    drawing = (tmp_path / 'schematics/compare.hgl').read_text(errors='ignore')
    assert 'INITIAL DESIGN' in drawing and 'END RESULT' in drawing
    assert 'DETAIL A' not in drawing  # Enlarged, so the model has no view like it


def test_a_mechanism_is_measured_in_studs_in_every_direction(tmp_path):
    if not tool_path('x2cad'):
        pytest.skip('Requires x2cad from ./setup.sh')
    folder = tmp_path / 'design'
    folder.mkdir()
    (folder / 'design.py').write_text("""import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from _sheet import STUD, Panel, box, sheet
TITLE, CREDIT, PALETTE = "Engine", "", {"black": "#1B2A34"}
PANELS = {"SIDE": Panel("front", [("BED", "black", box(0, 0, 8, 4, unit=STUD))], unit=STUD)}
plot = sheet(TITLE, "OUTLINE", PANELS, PALETTE)
""")
    report, status = schematics.schematics(folder, library_path(), details=True)
    assert status == 0, report
    for name in ('design', 'features'):
        assert 'BRICKS' not in (folder / f'{name}.hgl').read_text(errors='ignore')


def test_real_sheets_are_readable_images(tmp_path):
    if not tool_path('x2cad'):
        pytest.skip('Requires x2cad from ./setup.sh')
    path = model(tmp_path, 'long-name' * 12 + '.ldr', '0057 - top.ldr', '0108.ldr', title='[AI-GENERATED] Café, "Porto"')
    report, status = schematics.schematics(path, library_path())
    assert status == 0 and not any(sheet['warnings'] for sheet in report['sheets']), report
    for name, unit in dict(overview='PLATES', cuts='LDU', plans='LDU', submodels='PLATES').items():
        header = (tmp_path / f'schematics/{name}.png').read_bytes()[:24]
        assert max(struct.unpack('>II', header[16:24])) == 3000
        text = (tmp_path / f'schematics/{name}.hgl').read_text(errors='ignore')
        assert unit in text and all(f'LB{value}\x03' in text for value in ('--:--', '-- OF --', '--%'))  # `deliver` fills these in
        assert '3.2 X 1.6 X' in text  # Centimetres of a 2 x 4 brick
        assert '255,0,255' not in text and 'LBMISPLACED PART\x03' not in text  # The legend
        assert 'ESTIMATED MISPLACED PARTS' in text and 'ESTIMATED BUILDABILITY' in text
    review = tmp_path / 'final-review/review.json'
    review.parent.mkdir()
    marked = dict(model_sha256=hashlib.sha256(path.read_bytes()).hexdigest(), buildability=dict(marks={'': [0], '0108.ldr': [0]}))
    for digest in marked['model_sha256'], 'of an older model':
        review.write_text(json.dumps(dict(marked, model_sha256=digest)))
        assert schematics.schematics(path, library_path())[1] == 0
        for name in ('overview', 'cuts', 'plans', 'submodels'):  # In magenta, with a legend
            text = (tmp_path / f'schematics/{name}.hgl').read_text(errors='ignore')
            assert ('255,0,255' in text) is ('LBMISPLACED PART\x03' in text) is (digest != 'of an older model'), name
