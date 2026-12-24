"""Portable executable and resource resolution, independent of the working directory."""
import os
from pathlib import Path
import subprocess

import pytest

from ldraw_tools import common
from ldraw_tools.catalog import category_path
from ldraw_tools.discovery import DiscoveryIndex
from ldraw_tools.external import prepare_glb
from ldraw_tools import resources
from ldraw_tools.resources import search_models


def test_parts_library_precedence_and_missing_configuration(monkeypatch, tmp_path):
    monkeypatch.setattr(common, 'RESOURCE_DATA', tmp_path / 'data')
    primary = tmp_path / 'primary library'
    fallback = tmp_path / 'fallback library'
    explicit = tmp_path / 'explicit library'
    monkeypatch.setenv('LDRAW_DIR', str(primary))
    monkeypatch.setenv('LDRAWDIR', str(fallback))
    assert common.library_path(explicit) == explicit
    assert common.library_path() == primary
    monkeypatch.delenv('LDRAW_DIR')
    assert common.library_path() == fallback
    monkeypatch.setenv('LDRAW_DIR', '')
    assert common.library_path() == fallback
    monkeypatch.delenv('LDRAWDIR')
    with pytest.raises(ValueError, match='LDRAWDIR'):
        common.library_path()
    installed = tmp_path / 'data/ldraw'
    (installed / 'parts').mkdir(parents=True)
    assert common.library_path() == installed
    monkeypatch.setenv('LDRAW_DIR', str(explicit))
    assert common.library_path() == explicit


def test_resources_are_project_local_from_other_working_directories(monkeypatch, tmp_path, parts):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv('LDRAW_LIB_DIR', str(tmp_path / 'old library'))
    monkeypatch.setenv('MODELS_DIR', str(tmp_path / 'old models'))
    monkeypatch.delenv('LDRAW_CATEGORIES', raising=False)
    monkeypatch.delenv('LDRAW_SHADOW', raising=False)
    resources = common.ROOT / 'data'
    assert common.models_path() == resources / 'models-annotated'
    assert common.database_path() == resources / 'ldraw-info.db'
    assert category_path() == resources / 'categories'
    assert common.shadow_paths() == [resources / 'offLibShadow']
    index = DiscoveryIndex(parts, cache=tmp_path / 'cache')
    assert index.root == common.models_path()
    assert index.database == common.database_path()


def test_model_search_without_database_scans_project_sources(monkeypatch, tmp_path):
    monkeypatch.setattr(common, 'RESOURCE_DATA', tmp_path)
    models = tmp_path / 'models-annotated'
    models.mkdir()
    (models / 'boat.mpd').write_text('0 A small tugboat\n0 Name: boat.ldr\n')
    result = search_models('tugboat')
    assert result['source'] == str(models)
    assert result['results'][0]['path'] == str(models / 'boat.mpd')
    assert result['results'][0]['source_exists']


def test_glb_wrapper_resolves_paths_with_spaces(tmp_path, subtests):
    project = tmp_path / 'project with spaces'
    installed = project / 'data/ldraw'
    (installed / 'parts').mkdir(parents=True)
    wrapper = project / 'prepare-glb.sh'
    wrapper.write_text((common.ROOT / 'prepare-glb.sh').read_text())
    launcher = project / 'ldraw-agent'
    launcher.write_text('#!/bin/sh\nprintf "%s\\n" "$@"\n')
    launcher.chmod(0o755)
    primary, fallback, output = (str(tmp_path / name) for name in ('primary parts', 'fallback parts', 'export with spaces.glb'))
    for libraries, library in [(dict(LDRAWDIR=fallback), fallback), (dict(LDRAWDIR=fallback, LDRAW_DIR=''), fallback),
                               (dict(LDRAWDIR=fallback, LDRAW_DIR=primary), primary), ({}, str(installed))]:
        env = {k: v for k, v in os.environ.items() if k not in ('LDRAW_DIR', 'LDRAWDIR')} | libraries
        for mode, name, source in [('model', 'a model.mpd', project / 'data/models-annotated/a model.mpd'),
                                   ('part', '3001.dat', Path(library) / 'parts/3001.dat'), ('file', 'local model.mpd', 'local model.mpd')]:
            with subtests.test(f'{mode}, {libraries}'):
                result = subprocess.run(['sh', str(wrapper), '--' + mode, name, output],
                                        cwd=tmp_path, env=env, text=True, capture_output=True, check=True)
                assert result.stdout.splitlines() == ['--library', library, 'glb', str(source), '--output', output]


def test_glb_export_uses_project_converter(parts, tmp_path, monkeypatch):
    source = tmp_path / 'source model.mpd'
    source.write_text('0 Test source\n')
    target = tmp_path / 'output model.glb'
    calls = []

    def convert(command, **kwargs):
        calls.append(command)
        assert command[0] == str(common.ROOT / 'scripts/mpd2glb.sh')
        descriptions = Path(command[command.index('--descriptions') + 1])
        assert '3001.dat\t' in descriptions.read_text()
        Path(command[command.index('-o') + 1]).write_bytes(b'test conversion')
        return subprocess.CompletedProcess(command, 0, '', '')

    monkeypatch.setattr('ldraw_tools.external.subprocess.run', convert)
    prepare_glb(source, tmp_path / 'parts library', target, parts)
    assert calls[0][-1] == str(source)
    assert target.read_bytes() == b'test conversion'


def test_tool_resolution_local_then_path_and_renderer_override(monkeypatch, tmp_path):
    project = tmp_path / 'project with spaces'
    monkeypatch.setattr(common, 'ROOT', project)
    monkeypatch.delenv('LEOCAD', raising=False)
    monkeypatch.setattr(common.shutil, 'which', lambda name: '/system/bin/' + name)
    assert common.tool_path('jev-rerank') == '/system/bin/jev-rerank'
    local = project / 'bin/jev-rerank'
    local.parent.mkdir(parents=True)
    local.write_text('#!/bin/sh\nexit 0\n')
    local.chmod(0o644)
    assert common.tool_path('jev-rerank') == '/system/bin/jev-rerank'
    local.chmod(0o755)
    assert common.tool_path('jev-rerank') == str(local)
    renderer = project / 'bin/LeoCAD.app/Contents/MacOS/LeoCAD'
    renderer.parent.mkdir(parents=True)
    renderer.write_text('#!/bin/sh\nexit 0\n')
    renderer.chmod(0o755)
    # LeoCAD is the user's system install: a copy in bin/ is not preferred, PATH is.
    assert common.tool_path('leocad') == '/system/bin/leocad'
    monkeypatch.setenv('LEOCAD', '/custom path/LeoCAD')
    assert common.tool_path('leocad') == '/custom path/LeoCAD'


def _spec_fixture(tmp_path, monkeypatch, *, sidecar_text, pdftotext):
    import hashlib, json
    pdf = tmp_path / 'spec.pdf'
    pdf.write_bytes(b'%PDF fixture')
    if sidecar_text is not None:
        digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
        digest = digest if sidecar_text else 'stale'
        (tmp_path / 'spec.pages.json').write_text(json.dumps(dict(source='spec.pdf', sha256=digest, pages=['committed page'])))
    monkeypatch.setattr(resources, 'CACHE', tmp_path / 'cache')
    monkeypatch.setattr(resources.shutil, 'which', lambda name: '/usr/bin/pdftotext' if pdftotext else None)

    def extract(command, **kwargs):
        assert command[0] == 'pdftotext'
        return subprocess.CompletedProcess(command, 0, 'extracted page\f', '')
    monkeypatch.setattr(resources.subprocess, 'run', extract)
    return pdf


def test_spec_text_comes_from_the_committed_sidecar_or_pdftotext(tmp_path, monkeypatch):
    pdf = _spec_fixture(tmp_path, monkeypatch, sidecar_text=True, pdftotext=False)
    assert resources.spec_pages(pdf)['pages'] == ['committed page']
    # A stale sidecar falls back to pdftotext, and says so when that is missing.
    pdf = _spec_fixture(tmp_path, monkeypatch, sidecar_text=False, pdftotext=True)
    assert resources.spec_pages(pdf)['pages'] == ['extracted page']
    (tmp_path / 'none').mkdir()
    pdf = _spec_fixture(tmp_path / 'none', monkeypatch, sidecar_text=False, pdftotext=False)
    with pytest.raises(ValueError, match='Install Poppler'):
        resources.spec_pages(pdf)


def test_committed_specification_text_matches_the_pdf():
    import hashlib, json
    pdf = common.ROOT / 'docs/ldraw-specs.pdf'
    committed = json.loads((common.ROOT / 'docs/ldraw-specs.pages.json').read_text(encoding='utf-8'))
    assert committed['sha256'] == hashlib.sha256(pdf.read_bytes()).hexdigest()
    assert len(committed['pages']) > 100 and 'source' in committed and '/' not in committed['source']
