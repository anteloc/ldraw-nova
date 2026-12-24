"""Recoloured and mirrored copies of a section, and what a build keeps of an asset."""
import json

import pytest

from ldraw_tools.builder import build_plan, check_schema, load_plan
from ldraw_tools.identity import BuildError

UPRIGHT = '1 0 0 0 1 0 0 0 1'
HEADER = '0 Author: Tobias Buckdahn [brick.camp]\n0 !LICENSE Licensed under CC BY 4.0 : see https://brick.camp/legal\n0 !HISTORY 2026-12-23 [ldraw-nova] Imported'
ASSET = f'''0 FILE tower.ldr
0 A tower
0 Name: tower.ldr
{HEADER}
1 14 0 0 0 {UPRIGHT} 3001.dat
1 16 0 -24 0 {UPRIGHT} 3001.dat
1 25 0 -48 0 {UPRIGHT} roof.ldr
1 4 0 24 0 {UPRIGHT} foot.ldr
0 FILE roof.ldr
0 A roof
0 Name: roof.ldr
{HEADER}
1 14 0 0 0 {UPRIGHT} 3022.dat
1 16 0 -8 0 {UPRIGHT} 3022.dat
0 FILE foot.ldr
0 A foot
0 Name: foot.ldr
{HEADER}
1 71 0 0 0 {UPRIGHT} 3001.dat
0 FILE exploded.ldr
0 The tower pulled apart
0 Name: exploded.ldr
{HEADER}
1 14 0 0 0 {UPRIGHT} 3001.dat
'''


def build(folder, parts, *placements, **section):
    (folder / 'tower.mpd').write_text(ASSET)
    path = folder / 'host.plan.json'
    path.write_text(json.dumps(dict(version=1, author='Tests', assets=['tower.mpd'], sections=[
        dict(name='host.ldr', description='Host', steps=[list(placements)], **section)])))
    text, _, diagnostics = build_plan(load_plan(path), parts)
    assert not [d for d in diagnostics if d['severity'] == 'error'], diagnostics
    sections = {block.split('\n')[0]: block for block in text.replace('\r', '').split('0 FILE ')[1:]}
    return sections, diagnostics


def parts_of(section):
    return [line.split()[1:5] + [line.split(None, 14)[14]] for line in section.splitlines() if line.startswith('1 ')]


def tower(**changes):
    return dict(dict(id='tower', ref='tower.ldr', colour=15, at=[0, 0, 0]), **changes)


def test_recolour_changes_colours_and_nothing_else(official, tmp_path):
    sections, _ = build(tmp_path, official, tower(recolour={'14': 1, '25': 2}), tower(id='plain', at=[200, 0, 0]))
    name = 'tower-recolour-14-1-25-2.ldr'
    assert parts_of(sections['tower.ldr'])[0] == ['14', '0', '0', '0', '3001.dat'], 'the original stays as it is'
    assert parts_of(sections[name]) == [['1', '0', '0', '0', '3001.dat'], ['16', '0', '-24', '0', '3001.dat'],
                                        ['2', '0', '-48', '0', 'roof-recolour-14-1-25-2.ldr'], ['4', '0', '24', '0', 'foot.ldr']]
    assert parts_of(sections['roof-recolour-14-1-25-2.ldr']) == [['1', '0', '0', '0', '3022.dat'], ['16', '0', '-8', '0', '3022.dat']]
    assert [p[4] for p in parts_of(sections['host.ldr'])] == [name, 'tower.ldr']
    # The copy keeps its credit and says that it was changed.
    sections, _ = build(tmp_path, official, tower(recolour={'14': 1}))
    head = [line for line in sections['tower-recolour-14-1.ldr'].splitlines() if not line.startswith('1 ')]
    assert head[:6] == ['tower-recolour-14-1.ldr', '0 A tower (recoloured)', '0 Name: tower-recolour-14-1.ldr', *HEADER.splitlines()]
    # Colour 16 takes the colour of the placement.
    sections, _ = build(tmp_path, official, tower(recolour={'14': 16}))
    assert parts_of(sections['tower-recolour-14-16.ldr'])[0][0] == '16'


def test_errors_name_what_the_section_has(official, tmp_path):
    with pytest.raises(BuildError, match=r'tower.ldr has no colour 5; its colours are 4 Red, 14 Yellow, 25 Orange, 71 '):
        build(tmp_path, official, tower(recolour={'5': 1}))
    with pytest.raises(BuildError, match='Unknown or unsuitable colour 24'):
        build(tmp_path, official, tower(recolour={'14': 24}))
    with pytest.raises(BuildError, match="'tower/@9'.*@0 to @3"):
        build(tmp_path, official, tower(), dict(id='chimney', ref='3005.dat', colour=4, on=dict(to='tower/@9', stud=0)))
    plan = dict(version=1, author='Tests', sections=[dict(name='host.ldr', description='Host', steps=[[
        dict(id='brick', ref='3001.dat', colour=4, at=[0, 0, 0], recolour={'4': 1})]])])
    check_schema(plan)
    with pytest.raises(BuildError, match='recolour applies to a section'):
        build_plan(plan, official)


def test_placement_paths_and_anchors_reach_into_a_recoloured_section(official):
    """The copy has the same parts, so a plan can seat on them as on the original."""
    module = dict(name='module.ldr', description='Module', anchors={'top': dict(at=[0, 0, 0])}, steps=[[dict(id='brick', ref='3001.dat', colour=14, at=[0, 0, 0])]])
    lamp = dict(name='lamp.ldr', description='Lamp', anchors={'foot': dict(at=[0, 8, 0])}, steps=[[dict(id='plate', ref='3022.dat', colour=4, at=[0, 0, 0])]])
    plan = dict(version=1, author='Tests', sections=[dict(name='host.ldr', description='Host', steps=[[
        dict(id='m', ref='module.ldr', colour=15, at=[0, 0, 0], recolour={'14': 1}),
        dict(id='seated', ref='3024.dat', colour=2, on=dict(to='m/brick', stud=0)),
        dict(id='lamp', ref='lamp.ldr', colour=15, attach=dict(to='m', anchor='top', using='foot'), recolour={'4': 2})]]), module, lamp])
    text, _, diagnostics = build_plan(plan, official)
    assert not [d for d in diagnostics if d['severity'] == 'error']
    host = text.replace('\r', '').split('0 FILE ')[1]
    assert parts_of(host)[1:] == [['2', '-30', '-8', '-10', '3024.dat'], ['15', '0', '-8', '0', 'lamp-recolour-4-2.ldr']]


def test_a_mirrored_copy_has_one_header(official, tmp_path_factory, subtests):
    for recolour in [{}, {'recolour': {'14': 1}}]:
        with subtests.test('recoloured and mirrored' if recolour else 'mirrored'):
            tmp_path = tmp_path_factory.mktemp('case')
            sections, _ = build(tmp_path, official, tower(mirror='x', **recolour))
            name = 'tower-recolour-14-1-mirror-x.ldr' if recolour else 'tower-mirror-x.ldr'
            text = sections[name]
            assert [line for line in text.splitlines() if line.startswith('0 Name:')] == [f'0 Name: {name}']
            assert text.count('0 Author:') == text.count('0 !LICENSE') == text.count('0 !HISTORY') == 1
            assert 'mirrored in x' in text.splitlines()[1]


def test_a_copy_does_not_lose_a_generated_chain(official, subtests):
    for change in [dict(mirror='x'), dict(recolour={'7': 1})]:
        with subtests.test(str(change)):
            module = dict(name='chain.ldr', description='Chain', steps=[[
                dict(id='drive', ref='4019.dat', colour=7, at=[-60, 0, 0]), dict(id='idler', ref='4019.dat', colour=7, at=[60, 0, 0]),
                dict(id='links', colour=14, flex=dict(method='TECHNIC_CHAIN_LINK', wheels=['drive', 'idler']))]])
            plan = dict(version=1, author='Tests', sections=[dict(name='host.ldr', description='Host', steps=[[
                dict(id='copy', ref='chain.ldr', colour=7, at=[0, 0, 0], **change)]]), module])
            with pytest.raises(BuildError, match="chain.ldr holds the generated route 'links', which a copy would lose"):
                build_plan(plan, official)


def test_lint_leaves_a_recoloured_section_alone(official):
    """An edit to the section would change its recoloured copies too; the rest of the plan can still be merged."""
    from ldraw_tools.lint_plan import PlanDependencies
    row = [dict(id=name, ref='3005.dat', colour=14, at=[x, 0, 0]) for name, x in (('a', 0), ('b', 20))]
    plan = dict(version=1, author='Tests', sections=[
        dict(name='host.ldr', description='Host', steps=[[dict(id='m', ref='module.ldr', colour=15, at=[0, 0, 100], recolour={'14': 1}), *row]]),
        dict(name='module.ldr', description='Module', steps=[row])])
    limits = PlanDependencies(plan)
    pair = lambda: [dict(id='a'), dict(id='b')]
    assert limits.constraint('module.ldr', pair()) == 'recoloured_section'
    assert limits.constraint('host.ldr', pair()) is None


def test_a_plan_can_build_on_a_part_of_an_imported_section(official, tmp_path_factory, subtests):
    """Imported parts have no IDs, so they go by their line in the section, as reports name them: @0 is the first."""
    for change in [{}, dict(recolour={'14': 1}), dict(mirror='x')]:
        with subtests.test(str(change)):
            tmp_path = tmp_path_factory.mktemp('case')
            sections, _ = build(tmp_path, official, tower(**change),
                                dict(id='chimney', ref='3005.dat', colour=4, on=dict(to='tower/@2/@1', stud=0)),
                                dict(id='shoe', ref='3005.dat', colour=4, under=dict(to='tower/@3/@0', socket=0)))
            chimney, shoe = parts_of(sections['host.ldr'])[1:]
            assert chimney[2] == '-80' and shoe[2] == '48'


def test_a_build_leaves_out_the_sections_of_an_asset_that_nothing_uses(official, tmp_path):
    sections, diagnostics = build(tmp_path, official, dict(id='roof', ref='roof.ldr', colour=15, at=[0, 0, 0]))
    assert set(sections) == {'host.ldr', 'roof.ldr'}
    assert 'mpd.unreachable' not in {d['code'] for d in diagnostics}
    sections, _ = build(tmp_path, official, tower())
    assert set(sections) == {'host.ldr', 'tower.ldr', 'roof.ldr', 'foot.ldr'}
