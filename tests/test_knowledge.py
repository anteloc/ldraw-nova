import hashlib
import json
from pathlib import Path

import pytest

from ldraw_tools.knowledge import examples, resolve, search


def register(root, name, *, scope='construction', lesson='Supported wheel axle', aliases=None, **fields):
    folder=root/'examples'/name
    folder.mkdir(parents=True, exist_ok=True)
    entry=dict(id=name,title=name,scope=scope,lesson=lesson,aliases=aliases or ['test:'+name],families=['test'],**fields)
    (folder/'README.md').write_text('# '+name+'\n\n```ldraw-knowledge\n'+json.dumps([entry])+'\n```\n')
    return folder/'README.md'


def test_default_is_allowlisted_and_never_falls_back_to_research(tmp_path):
    register(tmp_path,'frame',lesson='Supported wheel axle')
    register(tmp_path,'inspiration',scope='inspiration',lesson='Quantum zeppelin')
    register(tmp_path,'held',scope='hold',lesson='Quantum zeppelin')
    register(tmp_path,'research',scope='research',lesson='Quantum zeppelin')
    raw=tmp_path/'examples/raw';raw.mkdir();(raw/'README.md').write_text('Quantum zeppelin')
    assert search('Quantum',root=tmp_path)['results']==[]
    assert [r['id'] for r in search('Quantum',scope='inspiration',root=tmp_path)['results']]==['inspiration']
    assert len(search('Quantum',scope='all',root=tmp_path)['results'])==3
    assert resolve('test:held',root=tmp_path)['scope']=='hold'


def test_guidance_returns_exact_heading_and_fresh_source(tmp_path):
    docs=tmp_path/'docs/agent';docs.mkdir(parents=True)
    page=docs/'routing.md';page.write_text('# Routing\nIntro\n## Tube departure\nPneumatic sleeve tangent.\n```text\n# not a heading\n```\n')
    (docs/'verification.md').write_text('# Historic\nPneumatic sleeve tangent.\n')
    result=search('sleeve',root=tmp_path)['results']
    assert len(result)==1
    assert result[0]['anchor']=='tube-departure' and result[0]['line']==3
    old=result[0]['source_sha256']
    page.write_text('# Routing\n## New direction\nPneumatic sleeve curvature.\n')
    new=search('curvature',root=tmp_path)['results'][0]
    assert new['source_sha256']!=old and new['anchor']=='new-direction'


def test_aliases_are_exact_and_ambiguous_short_names_fail(tmp_path):
    register(tmp_path,'truck',aliases=['vehicle:small'])
    register(tmp_path,'house',aliases=['building:small'])
    assert resolve('small',family='vehicle',root=tmp_path)['id']=='truck'
    with pytest.raises(ValueError,match='Ambiguous'):resolve('small',root=tmp_path)
    with pytest.raises(ValueError,match='Unknown'):resolve('../../truck',root=tmp_path)
    register(tmp_path,'collision',aliases=['vehicle:small'])
    with pytest.raises(ValueError,match='Duplicate'):examples(tmp_path)


def test_model_changes_hold_the_entry_without_rewriting_its_identity(tmp_path):
    model=tmp_path/'model.mpd';model.write_text('original source')
    identity=hashlib.sha256(model.read_bytes()).hexdigest()
    page=register(tmp_path,'stable',model='model.mpd',model_sha256=identity)
    original=page.read_bytes()
    assert search('axle',root=tmp_path)['results']
    model.write_text('changed source')
    assert not search('axle',root=tmp_path)['results']
    held=resolve('stable',root=tmp_path)
    assert held['scope']=='hold' and held['model_sha256']==identity
    assert page.read_bytes()==original


def test_paths_are_confined_and_queries_are_literals(tmp_path):
    register(tmp_path,'safe')
    assert search('" OR *',root=tmp_path)['results']==[]
    assert search('***',root=tmp_path)['results']==[]
    register(tmp_path,'escape',model='../outside.mpd')
    with pytest.raises(ValueError,match='escapes'):examples(tmp_path)


def test_non_default_entries_stay_out_of_default_search():
    root=Path(__file__).resolve().parents[1]
    by_alias={a:r for r in examples(root) for a in r['aliases']}
    assert by_alias['technic:service-platform']['id']==by_alias['technic:mounted-frame-named']['id']
    assert by_alias['reference:rounded-cockpit-shell']['scope']=='hold'
    assert 'body' in by_alias['reference:rounded-cockpit-shell']['lesson']
    assert all(r['scope'] not in {'hold','inspiration','research','diagnostic'}
               for r in search('',limit=1000,only_examples=True,root=root)['results'])


def test_cli_knowledge_does_not_initialize_parts(monkeypatch):
    from ldraw_tools.cli import parser, run
    monkeypatch.setattr('ldraw_tools.cli.get_parts',lambda *a,**k:pytest.fail('parts initialized'))
    args=parser().parse_args(['knowledge','search','pneumatic sleeve','--limit','2'])
    result,code=run(args)
    assert code==0 and result['engine']=='sqlite-fts5-bm25' and result['results']
    assert parser().parse_args(['examples']).family is None


def test_subject_heading_is_kept_for_sections_with_empty_parents(tmp_path):
    docs = tmp_path/'docs/agent/guides'; docs.mkdir(parents=True)
    (docs/'design.md').write_text('# Design\n## Vehicles\n### Shape\nBonnet cabin wheelbase.\n')
    result = search('wheelbase', root=tmp_path)['results'][0]
    assert result['headings'] == ['Design', 'Vehicles', 'Shape']
    assert result['line'] == 3


def test_export_aliases_and_directory_cannot_bypass_scope(tmp_path):
    from ldraw_tools.knowledge import check_directory_scope, export_directory
    register(tmp_path, 'held', scope='hold', aliases=['mechanism:old-name'])
    with pytest.raises(ValueError, match='blocked'):
        export_directory('old-name', family='mechanism', root=tmp_path)
    with pytest.raises(ValueError, match='blocked'):
        check_directory_scope(tmp_path/'examples/held', root=tmp_path)
    register(tmp_path, 'current')
    assert export_directory('test:current', root=tmp_path) == tmp_path/'examples/current'


def test_grouped_lessons_export_their_actual_source_directory(tmp_path):
    from ldraw_tools.knowledge import export_directory
    source = tmp_path/'examples/group/detail/source.mpd'
    source.parent.mkdir(parents=True); source.write_text('stable source')
    register(tmp_path, 'group', model='examples/group/detail/source.mpd',
             model_sha256=hashlib.sha256(source.read_bytes()).hexdigest())
    assert export_directory('group', root=tmp_path) == source.parent


def test_generated_gallery_does_not_admit_held_examples(tmp_path):
    from ldraw_tools.knowledge import write_compat_catalog
    register(tmp_path, 'current', lesson='Sideways panel attachment')
    register(tmp_path, 'retired', scope='hold', lesson='Old template')
    out = tmp_path/'catalog'; out.mkdir()
    write_compat_catalog('test', out, root=tmp_path)
    catalog = json.loads((out/'catalog.json').read_text())
    rows = catalog['examples'] + catalog['details']
    assert {r['id']: r['scope'] for r in rows} == {'current':'construction', 'retired':'hold'}
    html = (out/'index.html').read_text()
    assert 'Sideways panel attachment' in html and 'Old template' not in html


def test_boombox_review_matches_its_model():
    root = Path(__file__).resolve().parents[1]
    row = resolve('boombox',root=root)
    assert row['scope'] == 'construction'
    evidence = json.loads(Path(row['visual_review']).read_text())
    assert row['model_sha256'] == evidence['source_sha256']
    assert len(evidence['sections']) == 6


def test_archive_scope_is_rejected(tmp_path):
    register(tmp_path, 'old', scope='archive')
    with pytest.raises(ValueError, match='Invalid knowledge scope'):
        examples(tmp_path)


@pytest.mark.parametrize('identity', ['an225', 'courier-jet', 'airliner-engine', 'airliner-wheel-bogie'])
def test_removed_models_no_longer_resolve(identity):
    with pytest.raises(ValueError, match='Unknown'):
        resolve(identity)


def test_no_registration_points_into_the_removed_archive():
    root = Path(__file__).resolve().parents[1]
    assert not (root/'examples/archive').exists()
    paths = [str(row[key]) for row in examples(root) for key in ('guide', 'model', 'plan', 'generator', 'preview') if row.get(key)]
    assert not [p for p in paths if '/examples/archive/' in p]


def test_output_work_dirs_are_never_indexed(tmp_path):
    register(tmp_path, 'kept', lesson='Supported wheel axle')
    work = tmp_path/'output/half-done'
    work.mkdir(parents=True)
    entry = dict(id='half-done', title='half-done', scope='construction', lesson='Supported wheel axle',
                 aliases=['test:half-done'], families=['test'])
    (work/'README.md').write_text('```ldraw-knowledge\n'+json.dumps([entry])+'\n```\n')
    assert [r['id'] for r in examples(tmp_path)] == ['kept']
    assert [r['id'] for r in search('axle', root=tmp_path)['results']] == ['kept']


def test_registered_manual_export_carries_corrected_lesson(tmp_path):
    from ldraw_tools.manuals import export_manual
    row = resolve('submodel:s08-10267-christmas-tree')
    source = Path(row['model']).parent
    export_manual(source, tmp_path/'tree')
    readme = (tmp_path/'tree/README.md').read_text()
    assert 'Two different foliage face children' in readme
    assert 'repeating one face four times changes this source' in readme
    assert (tmp_path/'tree/source.mpd').read_bytes() == Path(row['model']).read_bytes()
    assert (tmp_path/'tree/visual-review.json').read_bytes() == (source/'visual-review.json').read_bytes()


def test_source_diversity_interleaves_without_losing_hits_or_scores(tmp_path):
    for name, group, lesson in [('a1', 'set:a', 'Hull brackets'), ('a2', 'set:a', 'Hull brackets'),
                                ('a3', 'set:a', 'Hull brackets'), ('b1', 'set:b', 'Hull brackets'),
                                ('c1', 'set:c', 'Hull brackets')]:
        register(tmp_path, name, lesson=lesson, source_group=group)
    register(tmp_path, 'hidden', lesson='Hull brackets', scope='inspiration', source_group='set:d')
    plain = search('hull', only_examples=True, root=tmp_path, limit=100, diversify='none')
    varied = search('hull', only_examples=True, root=tmp_path, limit=100, diversify='source')
    assert [r['id'] for r in varied['results']] == ['a1', 'b1', 'c1', 'a2', 'a3']
    assert varied['total'] == plain['total'] == 5
    assert {r['id']: r['score'] for r in varied['results']} == {r['id']: r['score'] for r in plain['results']}
    assert [r['retrieval_rank'] for r in varied['results']] == [1, 4, 5, 2, 3]
    first = search('hull', only_examples=True, root=tmp_path, limit=3, diversify='source')
    assert len({r['source_group'] for r in first['results']}) == 3 and first['truncated']
    assert search('unmatched', root=tmp_path, diversify='source')['results'] == []


def test_invalid_source_group_and_diversification_are_rejected(tmp_path):
    register(tmp_path, 'bad', source_group=[])
    with pytest.raises(ValueError, match='source_group'):
        examples(tmp_path)
    with pytest.raises(ValueError, match='diversification'):
        search('hull', root=tmp_path, diversify='random')
