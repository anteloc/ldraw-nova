"""`schematics` puts x2cad drawing scripts beside a finished model and draws them as PNG images."""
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


def test_a_model_without_submodels_has_no_submodel_sheet(tmp_path, fake_x2cad):
    report, _ = schematics.schematics(model(tmp_path), '/library')
    assert not (tmp_path / 'schematics/submodels.py').exists() and len(report['sheets']) == 3


def test_edited_and_added_scripts_are_drawn_and_never_overwritten(tmp_path, fake_x2cad):
    path = model(tmp_path)
    schematics.schematics(path, '/library')
    (tmp_path / 'schematics/overview.py').write_text('# my own overview\n')
    (tmp_path / 'schematics/gate.py').write_text('# an extra sheet\n')
    report, _ = schematics.schematics(path, '/library')
    assert (tmp_path / 'schematics/overview.py').read_text() == '# my own overview\n'
    assert report['created'] == [] and (tmp_path / 'schematics/gate.png').exists()


def test_a_section_gets_its_own_sheet(tmp_path, fake_x2cad):
    path = model(tmp_path, 'top.ldr')
    report, _ = schematics.schematics(path, '/library', sections=['top.ldr'], outdir=tmp_path / 'study')
    assert [sheet['image'] for sheet in report['sheets']] == [str(tmp_path / 'study/top.png')]
    assert 'build = b.model(MODEL, name="top.ldr")' in (tmp_path / 'study/top.py').read_text()
    with pytest.raises(ValueError, match='top.ldr'):
        schematics.schematics(path, '/library', sections=['missing.ldr'])


def test_a_broken_script_is_named_and_the_others_are_drawn(tmp_path, fake_x2cad):
    path = model(tmp_path)
    schematics.schematics(path, '/library')
    (tmp_path / 'schematics/gate.py').write_text('broken\n')
    report, status = schematics.schematics(path, '/library')
    assert status == 1 and not report['checks_passed']
    failed, = [sheet for sheet in report['sheets'] if 'error' in sheet]
    assert failed['source'].endswith('gate.py') and 'NameError: broken' in failed['error']


def test_real_sheets_are_readable_images(tmp_path):
    if not tool_path('x2cad'):
        pytest.skip('Requires x2cad from ./setup.sh')
    path = model(tmp_path, 'long-name' * 12 + '.ldr', '0057 - top.ldr', '0108.ldr', title='[AI-GENERATED] Café, "Porto"')
    report, status = schematics.schematics(path, library_path())
    assert status == 0 and not any(sheet['warnings'] for sheet in report['sheets']), report
    for name in ('overview', 'cuts', 'plans', 'submodels'):
        header = (tmp_path / f'schematics/{name}.png').read_bytes()[:24]
        assert max(struct.unpack('>II', header[16:24])) == 3000
