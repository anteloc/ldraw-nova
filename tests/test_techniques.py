"""Technique examples from brick.camp: named sections, a page that says how to use them, credit kept, no part lost."""
import importlib.util
import json
from pathlib import Path
import re

import pytest

from ldraw_tools import cli, knowledge
from ldraw_tools.builder import build_plan, load_plan
from ldraw_tools.common import moved_to
from ldraw_tools.document import parse_source

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('techniques', ROOT / 'scripts/techniques.py')
techniques = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(techniques)

UPRIGHT = '1 0 0 0 1 0 0 0 1'
BOARD = f'''0 Two plates, a brick and a wall
0 Name: brickcamp-7.ldr
0 Author: Tobias Buckdahn [brick.camp]
0 !LICENSE Licensed under CC BY 4.0 : see https://brick.camp/legal
1 14 0 0 0 {UPRIGHT} 3023b.dat
1 25 0 8 0 {UPRIGHT} 3023b.dat
1 25 0 8 0 {UPRIGHT} 3023b.dat
1 4 200 0 0 {UPRIGHT} 3001.dat
1 4 400 0 0 {UPRIGHT} SideWall.ldr
0 NOFILE
0 FILE SideWall.ldr
0 Wall
0 Name: SideWall.ldr
1 4 0 0 0 {UPRIGHT} 3001.dat
0 NOFILE
'''


def prepared(folder, text, entry='0007'):
    path = folder / f'{entry}.mpd'
    path.write_text(techniques.normalise(text, entry))
    return path


def note(**changes):
    return dict(dict(
        id='0007', title='Stack plates beside a brick', name='plate-stack', family='offsets', need='I want a stack',
        how='The upper plate sits on the lower one.', numbers='16 LDU high', key_parts={'3023b': 'both layers'},
        objects=[dict(name='stack', role='result', section='0007.ldr', lines='0-1', description='Two plates.'),
                 dict(name='brick', role='aid', section='0007.ldr', lines='2', description='A brick to compare with.'),
                 dict(name='wall', role='variant', section='0007.ldr', lines='3', description='The same as a wall.'),
                 dict(name='wall-section', role='segment', section='0007 - side-wall.ldr', lines='0', description='The wall.')],
        mount='Undersides face down.', adapt='Add plates.', care='', search=['stack', 'plates', 'pile', 'layers'], unsure=''), **changes)


# The script -----------------------------------------------------------------------------------------------------------

def test_prepared_sections_start_with_the_entry_number_and_list_no_part_twice(tmp_path):
    text = techniques.normalise('0 FILE brickcamp-7.ldr\n' + BOARD, '0007')
    lines = text.splitlines()
    assert [l for l in lines if l.startswith('0 FILE')] == ['0 FILE 0007.ldr', '0 FILE 0007 - side-wall.ldr']
    assert [l for l in lines if l.startswith('0 Name:')] == ['0 Name: 0007.ldr', '0 Name: 0007 - side-wall.ldr']
    assert sum(l.startswith('1 25') for l in lines) == 1
    assert f'1 4 400 0 0 {UPRIGHT} 0007 - side-wall.ldr' in lines


def test_prepared_parts_carry_the_number_the_library_uses_now(official):
    text = techniques.renumber(f'0 FILE 0007.ldr\r\n1 25 0 0 0 {UPRIGHT} 3023.dat\r\n1 4 0 8 0 {UPRIGHT} 0007 - side-wall.ldr\r\n', official)
    assert text.split('\r\n')[1:3] == [f'1 25 0 0 0 {UPRIGHT} 3023b.dat', f'1 4 0 8 0 {UPRIGHT} 0007 - side-wall.ldr']


def test_listing_numbers_every_part_and_names_what_is_joined(official, tmp_path):
    text = techniques.listing(prepared(tmp_path, BOARD), official)
    assert 'section 0007.ldr' in text and 'section 0007 - side-wall.ldr' in text
    assert '3023b.dat' in text and 'Plate  1 x  2' in text and 'up -Y' in text
    assert 'Joined: 0-1' in text and 'stud' in text


def test_a_complete_note_has_no_problems(official, tmp_path):
    assert techniques.problems(note(), prepared(tmp_path, BOARD), official) == []


@pytest.mark.parametrize('changes, message', [
    (dict(objects=note()['objects'][1:]), 'lines 0-1 are in no object'),
    (dict(objects=[*note()['objects'], dict(name='again', role='variant', section='0007.ldr', lines='2', description='Twice.')]), 'line 2 is in two objects'),
    (dict(key_parts={'3024': 'not used'}), '3024 is not in the model'),
    (dict(family='stacks'), 'family'),
    (dict(name='Plate Stack'), 'name'),
    (dict(how=''), 'how is empty'),
    (dict(objects=[dict(o, role='variant') for o in note()['objects']]), 'no object has the role result'),
    (dict(objects=[dict(note()['objects'][0], lines='0'), dict(note()['objects'][0], name='upper', lines='1'), *note()['objects'][1:]]), 'lines 0 and 1 are joined'),
])
def test_problems_are_named(changes, message, official, tmp_path):
    found = techniques.problems(note(**changes), prepared(tmp_path, BOARD), official)
    assert any(message in p for p in found), found


def test_things_on_a_shared_baseplate_are_separate_objects(official, tmp_path):
    path = model(tmp_path, f'1 71 0 0 0 {UPRIGHT} 3958.dat', f'1 4 -40 -24 0 {UPRIGHT} 3003.dat', f'1 14 40 -24 0 {UPRIGHT} 3003.dat')
    objects = [dict(name=name, role=role, section='0007.ldr', lines=line, description='A thing.')
               for name, role, line in (('stand', 'aid', '0'), ('left', 'result', '1'), ('right', 'variant', '2'))]
    assert techniques.problems(note(objects=objects, key_parts={'3003': 'block'}), path, official) == []
    objects[0]['role'] = 'variant'
    assert any('make them one' in p for p in techniques.problems(note(objects=objects, key_parts={'3003': 'block'}), path, official))


def joined(folder, path, facts, parts):
    """Join the section to a wide plate as its page says; count the stud joints between the two."""
    way = facts['way']
    options = {name: facts[key] for key, name in techniques.FIELDS[way].items() if key in facts}
    plan = folder / 'host.plan.json'
    plan.write_text(json.dumps(dict(version=1, author='Tests', assets=[str(path)], sections=[dict(name='host.ldr', description='Host', steps=[[
        dict(id='base', ref='41539.dat', colour=2, at=[0, 0, 0]),
        {'id': 'technique', 'ref': '0007.ldr', 'colour': 15, way: dict(options, to='base', **{'on': dict(stud=27), 'under': dict(socket=27)}[way])}]])])))
    text, model, diagnostics = build_plan(load_plan(plan), parts)
    assert not [d for d in diagnostics if d['severity'] == 'error'], diagnostics
    built = folder / 'host.mpd'
    built.write_text(text)
    found = techniques.joints(*techniques.inspected(built, 'host.ldr', parts))
    return sum(count for kinds in found.values() for count in kinds.values())


def model(folder, *lines):
    return prepared(folder, '\n'.join(['0 Sample', '0 Name: x', '0 Author: Tests', *lines]) + '\n')


def test_mount_seats_a_turned_foot_on_the_grid_of_the_host(official, tmp_path):
    turned = '0.866025 0 0.5 0 1 0 -0.5 0 0.866025'
    path = model(tmp_path, f'1 4 100 -8 50 {turned} 3020.dat', f'1 4 100 -16 50 {turned} 3020.dat')
    facts = techniques.mount(path, '0007.ldr', official)
    assert (facts['way'], facts['fits']) == ('on', 8) and 'clear' not in facts and 'past' not in facts
    assert joined(tmp_path, path, facts, official) == 8


def test_mount_asks_for_a_clear_host_when_the_foot_leaves_the_grid(official, tmp_path):
    turned = '0.707107 0 0.707107 0 1 0 -0.707107 0 0.707107'
    facts = techniques.mount(model(tmp_path, f'1 4 0 0 0 {UPRIGHT} 3024.dat', f'1 4 60 0 0 {turned} 3021.dat'), '0007.ldr', official)
    assert (facts['fits'], facts['roll']) == (6, 45), 'it stands on the larger foot'
    assert facts['clear']['x'][0] < -40, 'the area to keep clear reaches under the post'


def test_mount_finds_undersides_that_open_sideways(official, tmp_path):
    path = model(tmp_path, '1 4 0 0 0 1 0 0 0 0 1 0 -1 0 3020.dat')
    facts = techniques.mount(path, '0007.ldr', official)
    assert facts['axis'] in ('+Z', '-Z') and joined(tmp_path, path, facts, official) == facts['fits'] == 8


def test_mount_hangs_a_build_with_studs_on_every_side(official, tmp_path):
    """Two plates back to back: no underside is free, so the host goes on top of its studs."""
    path = model(tmp_path, f'1 4 0 0 0 {UPRIGHT} 3020.dat', '1 4 0 16 0 1 0 0 0 -1 0 0 0 -1 3020.dat')
    facts = techniques.mount(path, '0007.ldr', official)
    assert facts['way'] == 'under' and joined(tmp_path, path, facts, official) == facts['fits'] == 8


def test_mount_skips_an_underside_that_no_host_can_reach(official, tmp_path):
    """The plate's underside is open, but a tile lies 8 LDU below it: only its studs are left."""
    path = model(tmp_path, f'1 4 0 0 0 {UPRIGHT} 3022.dat', f'1 4 0 16 0 {UPRIGHT} 3068b.dat', f'1 4 0 24 0 {UPRIGHT} 3068b.dat')
    assert techniques.mount(path, '0007.ldr', official)['at'][1] == 32, 'the lowest tile is the foot'


def test_mount_takes_the_outer_one_of_a_socket_listed_twice(official, tmp_path):
    """The library lists each socket of this hinge brick twice, 0.4 LDU apart."""
    facts = techniques.mount(model(tmp_path, f'1 4 0 0 0 {UPRIGHT} 30386.dat'), '0007.ldr', official)
    assert (facts['at'][1], facts['fits']) == (24, 2)


def test_mount_asks_for_a_clear_host_when_a_stud_beside_the_foot_is_in_the_way(official, tmp_path):
    """A tile on edge beside the foot is only 8 LDU wide, but the host's next stud reaches into it."""
    path = model(tmp_path, f'1 4 0 0 0 {UPRIGHT} 3022.dat', '1 4 20 -2 0 0 1 0 0 0 1 1 0 0 3069b.dat')
    assert 'clear' in techniques.mount(path, '0007.ldr', official)


def test_risers_lift_deep_parts_over_the_studs_of_the_host(official, tmp_path):
    """The foot's underside is at 8 LDU, a dish beside it reaches 24: two plates would leave it on the host's studs."""
    path = model(tmp_path, f'1 4 0 0 0 {UPRIGHT} 3022.dat', '1 4 40 16 0 1 0 0 0 0 -1 0 1 0 3070b.dat')
    facts = techniques.mount(path, '0007.ldr', official)
    assert (facts['at'][1], facts['past']) == (8, 18) and techniques.risers(facts) == 3
    assert 'through 3 stacked 1 x 1 round plates (85861)' in techniques.seat_words(facts)
    assert techniques.risers(dict(clear={})) == 1 and techniques.risers({}) == 0


# The catalogue --------------------------------------------------------------------------------------------------------

PAGES = sorted((ROOT / 'examples/techniques').glob('*/README.md'))


def entry(page):
    return techniques.metadata(page.read_text())


def test_every_brick_camp_model_has_a_page():
    assert len(PAGES) == techniques.ENTRIES


@pytest.mark.parametrize('page', PAGES, ids=lambda p: p.parent.name)
def test_page_is_complete_and_its_model_kept_every_part(page, official):
    row, text = entry(page), page.read_text()
    model = parse_source(page.parent / 'model.mpd')
    for heading in ('**Need:**', '**How it works:**', '**Numbers:**', '**Key parts:**', '**Adapt:**', '## Place it', 'CC BY 4.0'):
        assert heading in text, heading
    assert row['kind'] == 'technique' and row['source'].startswith('https://brick.camp/entry/') and row['source'] in text
    names = {s.name for s in techniques.section_table(model).values()} | {p.reference for s in techniques.section_table(model).values() for p in s.pieces}
    assert row['section'] in names and row['section'] in text
    assert techniques.digest(model) == row['parts_digest'], 'a part was lost, moved or recoloured'
    assert (page.parent / 'image.png').stat().st_size > 1000
    assert not [c for c in row['key_parts'] if moved_to(official.part(code=c))], 'name the code the library uses now'


def test_search_opens_the_page_and_show_prints_it():
    found = knowledge.brief(knowledge.search('column with sixteen flat sides', family='technique', limit=1)['results'][0])
    assert found['open'] == 'examples/techniques/0057-sixteen-sided-column/README.md' and found['image'].endswith('/image.png')
    shown = knowledge.detail(knowledge.resolve('technique-0057'))
    assert '"assets"' in shown['text'] and '**Numbers:**' in shown['text'] and 'ldraw-knowledge' not in shown['text']


def test_part_names_techniques_that_rely_on_it():
    report, _ = cli.run(cli.parser().parse_args(['part', '4733']))
    rows = [entry(p) for p in PAGES]
    using = [r for r in rows if '4733' in r['key_parts']]
    assert report['techniques']['total'] == len(using) and len(report['techniques']['first']) == min(5, len(using))
    assert all(any(line == f'{r["id"]}: {r["title"]}' for r in using) for line in report['techniques']['first'])
    unused, _ = cli.run(cli.parser().parse_args(['part', '4070']))
    assert ('techniques' in unused) == any('4070' in r['key_parts'] for r in rows)
    old, now = (cli.run(cli.parser().parse_args(['part', code]))[0] for code in ('3023', '3023b'))
    assert old['moved_to'] == '3023b.dat' and old['techniques'] == now['techniques']


@pytest.mark.parametrize('half', (0, 1))
def test_every_technique_builds_into_a_plan_with_its_credit(half, official, tmp_path):
    """Half of them in one model (a plan lists at most 200 assets): nothing collides or breaks, author and licence stay."""
    rows = [entry(p) for p in PAGES[half::2]]
    plan = tmp_path / 'all.plan.json'
    plan.write_text(json.dumps(dict(version=1, author='Tests', assets=[str(ROOT / r['model']) for r in rows], sections=[dict(
        name='all.ldr', description='Every technique', steps=[[
            dict(id=r['id'], ref=r['section'], colour=15, at=[2000 * (n % 16), 0, 2000 * (n // 16)]) for n, r in enumerate(rows)]])])))
    text, _, diagnostics = build_plan(load_plan(plan), official)
    assert not [d for d in diagnostics if d['severity'] == 'error' or d.get('replacement')]
    sections = text.replace('\r', '').split('0 FILE ')[1:]
    for row in (r for r in rows if not r['section'].endswith('.dat')):  # some techniques are a single library part
        section = next(s for s in sections if s.startswith(row['section'] + '\n'))
        assert 'brick.camp' in section and '0 !LICENSE Licensed under CC BY 4.0' in section, row['id']


def test_guide_is_short_names_real_techniques_and_its_example_builds(official):
    text = (ROOT / 'docs/agent/guides/advanced-techniques.md').read_text()
    assert len(text) <= 6000, 'agents read it while they build: at most 1,500 tokens'
    named = set(re.findall(r'\b0\d{3}\b', text))
    assert len(named) > 20 and named <= {entry(p)['id'][-4:] for p in PAGES}
    assets, placements = re.search(r'```json\n("assets": .*?),\n\n(.*?)\n```', text, re.S).groups()
    support = [dict(id='roof', ref='3022.dat', colour=71, at=[0, 0, 0]), dict(id='riser', ref='85861.dat', colour=71, on=dict(to='roof'))]
    plan = dict(json.loads('{' + assets.replace('../../', f'{ROOT}/') + '}'), version=1, author='Tests', sections=[
        dict(name='guide.ldr', description='The example of the guide', steps=[[*support, *json.loads(f'[{placements}]')]])])
    built, _, diagnostics = build_plan(plan, official)
    assert not diagnostics and '-recolour-' in built
