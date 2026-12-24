"""The parts shelf: what `search parts` offers first, and proof that those parts can be placed."""
import json
import subprocess

import pytest

from ldraw_tools.builder import build_plan
from ldraw_tools.common import DATA, ROOT, library_path
from ldraw_tools.geometry import analyze_geometry
from ldraw_tools.part_metadata import search_parts
from ldraw_tools.placement import interfaces

DATASET = json.loads((DATA / 'parts-shelf.json').read_text())
SHELF, RESERVE = DATASET['shelf'], DATASET['reserve']


def codes(query, **options):
    return [r['code'].removesuffix('.dat') for r in search_parts(query, **options)['results']]


def test_search_offers_shelf_then_reserve_then_other_bricks():
    rows = search_parts('brick', limit=2000)['results']
    order = {'shelf': 0, 'reserve': 1, None: 2}
    tiers = [order[r.get('tier')] for r in rows]
    assert tiers == sorted(tiers) and set(tiers) == {0, 1, 2}


def test_search_hides_fragments_internal_renamed_and_duplo_parts(subtests):
    for query in ['cone 4 x 4', 'cylinder', 'edge', 'stud']:
        with subtests.test(query):
            hidden = set(DATASET['fragments']) | set(DATASET['moved'])
            for row in search_parts(query, limit=5000)['results']:
                code = row['code'].removesuffix('.dat')
                assert '/' not in code and code not in hidden and row['description'][0] not in '~=_|'
                assert 'duplo' not in row['description'].casefold()


def test_every_shelf_and_reserve_part_can_be_found():
    assert set(SHELF) | set(RESERVE) <= set(codes('.dat', limit=50000))


def test_search_understands_sizes_and_what_a_part_does():
    assert codes('plate 1 x 2', limit=1) == ['3023b'] and codes('cone 4 x 4', limit=1)[0] in {'3943b', '4742'}
    assert '11212' not in codes('plate 1 x 2', limit=5000)  # Plate 3 x 3
    assert codes('window 1 x 2 x 2', limit=1)[0] in {'60592', '60601'}
    assert '87087' in codes('brick side studs', limit=20)
    assert '3069b' in codes('smooth top 1 x 2', limit=20)
    assert all('side studs' in r['does'] for r in search_parts('side studs')['results'])


def test_an_exact_code_is_always_answered_and_a_fitted_part_names_its_frame():
    renamed = search_parts('3023')['results'][0]
    assert renamed['code'] == '3023.dat' and renamed['moved_to'] == '3023b.dat'
    assert codes('4-4edge') == ['4-4edge'] and 'stud4' in codes('stud4', everything=True)
    glass = search_parts('60602')['results'][0]
    assert glass['seat'] == 'kit' and glass['kit'][0]['frame'] == '60593' and glass['kit'][0]['at'] == [0, 0, 0]


@pytest.mark.exhaustive
def test_the_shelf_matches_the_installed_connectors(official):
    """Fails when parts-shelf.json is stale; run scripts/parts_shelf.py."""
    for code, entry in SHELF.items():
        data = interfaces(official, code)
        for kind in ('studs', 'sockets'):
            assert sum(entry.get(kind, {}).values()) == len(data[kind]), code


@pytest.fixture(scope='module')
def seated(official, tmp_path_factory):
    """Each part the shelf places with `on`, on a plate, or with a plate on its first stud when it has no socket;
    and each kit in its frame. One cell per case."""
    first, second, joined = [], [], []
    cases = [(c, None) for c, e in SHELF.items() if e['seat'] == 'on'] + [(c, k) for c, e in SHELF.items() for k in e.get('kit', [])]
    for index, (code, kit) in enumerate(cases):
        at, name, data = [1000 * (index % 20), 0, 1000 * (index // 20)], f'{index}-{code}', interfaces(official, code)
        if kit:
            first.append(dict(id=f'frame-{name}', ref=kit['frame'] + '.dat', colour=4, at=at))
            second.append(dict(id=f'part-{name}', ref=code + '.dat', colour=15, matrix=kit['matrix'],
                               at=[a + b for a, b in zip(at, kit['at'])]))
        elif data['sockets']:
            first.append(dict(id=f'base-{name}', ref='3024.dat', colour=4, at=at))
            second.append(dict(id=f'part-{name}', ref=code + '.dat', colour=15, on=dict(to=f'base-{name}')))
        else:
            first.append(dict(id=f'part-{name}', ref=code + '.dat', colour=15, at=at))
            second.append(dict(id=f'top-{name}', ref='3024.dat', colour=4,
                               on=dict(to=f'part-{name}', face=data['studs'][0]['face'])))
        joined.append(kit is None)
    text, model, diagnostics = build_plan(dict(version=1, author='Test', sections=[
        dict(name='shelf.ldr', description='Shelf', steps=[first, second])]), official)
    assert not [d for d in diagnostics if d['severity'] == 'error']
    path = tmp_path_factory.mktemp('shelf') / 'shelf.mpd'
    path.write_text(text)
    return dict(path=path, model=model, names=[entry['id'] for entry in second], joined=joined)


def test_every_shelf_part_seated_by_on_is_connected(official, seated):
    count = len(seated['names'])
    contacts = analyze_geometry(seated['model'], official, contacts='all', output_limit=5000)['contacts']
    pairs = {tuple(c['instances']) for c in contacts}
    assert not [n for i, n in enumerate(seated['names']) if seated['joined'][i] and (i, i + count) not in pairs]


def test_no_shelf_seat_or_kit_cuts_into_its_partner(seated):
    report = seated['path'].with_suffix('.json')
    subprocess.run([ROOT / 'bin/ldraw-mujoco', 'interference', seated['path'], '--library', library_path(), '--report', report],
                   check=False, capture_output=True)
    pairs = json.loads(report.read_text())['pairs']
    assert not [(p['depth_ldu'], [q['reference'] for q in p['parts']]) for p in pairs]
