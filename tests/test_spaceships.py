from types import SimpleNamespace
from pathlib import Path

import pytest

from ldraw_tools.geometry import geometry_complete
from ldraw_tools.examples import search_examples
from ldraw_tools.spaceships import default_reference, design_brief, export_spaceship


def test_mesh_completeness_does_not_confuse_connector_warnings_with_missing_solids():
    def diagnostic(code,severity='warning'):
        return SimpleNamespace(to_dict=lambda:dict(code=code,severity=severity))
    def inspection(*diagnostics,skipped=()):
        return SimpleNamespace(skipped_geometry=skipped,diagnostics=diagnostics)
    assert geometry_complete(inspection())
    assert geometry_complete(inspection(diagnostic('connection.invalid_transform')))
    assert not geometry_complete(inspection(diagnostic('geometry.incomplete')))
    assert not geometry_complete(inspection(diagnostic('connection.invalid_transform','error')))
    assert not geometry_complete(inspection(skipped=['unresolved part']))


def test_spaceship_briefs_differ_and_leave_the_technique_open():
    fighter, freighter, capital = [design_brief(k) for k in ('starfighter', 'freighter', 'capital-ship')]
    assert fighter['modules'] != freighter['modules'] != capital['modules']
    assert any('display mount' in s for s in capital['modules']) and any('cargo' in s for s in freighter['modules'])
    for brief in (fighter, freighter, capital):
        assert brief['construction'] is None and brief['default_reference'] is None
        assert 'halcyon' not in brief['references'] and all(not key.endswith('-study') for key in brief['references'])
    # A caller may change its brief; the next one starts fresh.
    fighter['palette']['hull'] = 4
    fighter['references'].clear()
    assert design_brief('starfighter')['palette']['hull'] == 71 and design_brief('starfighter')['references']
    with pytest.raises(ValueError):
        design_brief('road')


def test_inspiration_sources_cannot_be_exported_as_checked_assemblies(tmp_path, monkeypatch):
    import json
    monkeypatch.setattr('ldraw_tools.spaceships.ROOT',tmp_path)
    atlas=tmp_path/'examples/spaceship-atlas';atlas.mkdir(parents=True)
    row = dict(id='star-destroyer-study', title='Inspiration ship', scope='inspiration',
               lesson='Shape only', aliases=['spaceship:star-destroyer-study'], families=['spaceship'])
    (atlas/'README.md').write_text('```ldraw-knowledge\n'+json.dumps([row])+'\n```\n')
    with pytest.raises(ValueError,match='inspiration'):
        export_spaceship('star-destroyer-study',tmp_path/'ship')
    assert not (tmp_path/'ship').exists()
    with pytest.raises(ValueError,match='Unknown'):
        export_spaceship('../../unknown',tmp_path/'ship')


def test_spaceship_search_varies_its_sources_and_holds_back_inspiration():
    from ldraw_tools.knowledge import search
    assert any(r['key'] == 'halcyon' for r in search_examples('halcyon', family='spaceship')['results'])
    assert not default_reference()['default']
    assert search_examples('nacelle', family='spaceship', details=True)['results']
    varied = search_examples(family='spaceship', limit=100)['results']
    plain = search_examples(family='spaceship', limit=100, diversify='none')['results']
    assert {r['id'] for r in varied} == {r['id'] for r in plain} and all(r['scope'] != 'inspiration' for r in varied)
    assert len({r['source_group'] for r in varied[:5]}) == 5
    report = search('hull shell', family='spaceship', technique='snot', limit=6)
    assert report['diversification'] == 'source' and len({r['source_group'] for r in report['results'][:4]}) >= 3
    assert all('retain_' not in r['excerpt'] for r in report['results'])


def test_halcyon_export_preserves_editable_design_and_protects_existing_work(tmp_path):
    import importlib.util
    import json
    reference = default_reference()
    destination = tmp_path/'ship'
    report = export_spaceship('halcyon', destination)
    assert report['scope'] == 'design-reference'
    for key in ['model', 'plan', 'generator', 'preview', 'visual_review']:
        original = Path(reference[key])
        assert (destination/original.name).read_bytes() == original.read_bytes()
    spec = importlib.util.spec_from_file_location('exported_halcyon', destination/'generate.py')
    generator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(generator)
    assert generator.build() == json.loads(Path(report['plan']).read_text())
    with pytest.raises(ValueError, match='exists'):
        export_spaceship('halcyon', destination)
    export_spaceship('halcyon', destination, force=True)
    with pytest.raises(ValueError, match='separate'):
        export_spaceship('halcyon', Path(reference['guide']).parent, force=True)


def test_spaceship_metadata_cli_does_not_initialize_parts_and_has_no_default_help(monkeypatch):
    import argparse
    from ldraw_tools.cli import parser, run
    monkeypatch.setattr('ldraw_tools.cli.get_parts', lambda *a, **k: pytest.fail('parts initialized'))
    root = parser()
    subcommands = next(a for a in root._actions if isinstance(a, argparse._SubParsersAction))
    help_text = subcommands.choices['spaceship'].format_help().lower()
    assert 'halcyon' not in help_text
    for command in [['spaceship', 'list', '--limit', '5'], ['spaceship', 'details', '--limit', '5'],
                    ['spaceship', 'brief', 'starfighter']]:
        result, status = run(root.parse_args(command))
        assert status == 0
        if 'results' in result:
            assert len({r['source_group'] for r in result['results']}) == 5
        else:
            assert result['default_reference'] is None and result['reference_selection']['workflow']
            assert 'Halcyon' not in result['construction_strategy']
