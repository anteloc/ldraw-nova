"""`finalize` orders the building steps so that a person can follow them, without moving a part."""
from collections import Counter
from pathlib import Path

from ldraw_tools import buildability
from ldraw_tools.building_order import make_followable
from ldraw_tools.document import parse_source
from ldraw_tools.finalize import LICENCE, finalize

STEP, FLAT, TURNED = '0 STEP', '1 0 0 0 1 0 0 0 1', '0 0 1 0 1 0 -1 0 0'


def write(tmp_path, **sections):
    """An MPD with the main model first; each section is a list of placements: (colour, position, matrix, reference), or STEP."""
    lines = []
    for name, placements in sections.items():
        title = '[AI-GENERATED] Main' if name == 'main' else name.title()
        lines += [f'0 FILE {name}.ldr', f'0 {title}', f'0 Name: {name}.ldr', '0 Author: Test', '0 !LDRAW_ORG Model', LICENCE]
        for number, placement in enumerate(placements):
            lines += [f'0 // {name}-{number}: {placement[-1]}', '1 ' + ' '.join(map(str, placement))] if placement != STEP else [STEP]
        lines.append('0 NOFILE')
    path = tmp_path / 'ai-order.mpd'
    path.write_bytes(('\r\n'.join(lines) + '\r\n').encode())
    return path


def placed(path):
    rounded = lambda values: tuple(round(value, 3) + 0.0 for value in values)
    return Counter((str(one.colour), one.reference, rounded((one.position.x, one.position.y, one.position.z)),
                    *map(rounded, one.matrix.rows)) for one in parse_source(path).iter_occurrences())


def with_comments(path):
    """Every line that places something, with the comment above it."""
    lines = path.read_text().splitlines()
    return {(above, line) for above, line in zip(lines, lines[1:]) if line.startswith('1 ')}


def test_steps_can_be_followed_and_no_part_moves(tmp_path_factory, official, subtests):
    wall = [(4, f'{x} {-24 * course} 0', FLAT, '3001.dat') for course in range(1, 5)
            for x in (range(-80, 120, 80) if course % 2 else (-40, 40))]
    wall += [(2, f'{x} 0 0', FLAT, '3036.dat') for x in (-60, 60)]
    brick, tall = '3005.dat', [(16, f'-70 {y} 0', FLAT, '3005.dat') for y in (-24, -48, -72)]
    frame = [(16, '0 0 0', FLAT, '3460.dat'), *tall, (16, '70 -24 0', FLAT, brick), (16, '0 -80 0', FLAT, '3460.dat')]
    arm = [(16, '70 -48 30', TURNED, '3010.dat'), (14, '70 -72 0', FLAT, brick), (16, '70 -72 60', FLAT, brick)]
    lamps = [(16, '0 0 0', FLAT, '3024.dat'), (14, '40 0 0', FLAT, '3024.dat')]
    layers = [(4, f'{x} {-8 * layer} 0', FLAT, '3036.dat') for layer in range(3) for x in (0, 160)]
    cases = {
        'plates that hide each other': dict(main=layers),
        'a wall in the wrong order': dict(main=[*wall[7:], STEP, *wall[2:7], STEP, *wall[:2]]),
        'two submodels that hold each other, twice': dict(frame=frame, arm=arm, main=[
            (colour, place, matrix, f'{name}.ldr') for place, matrix in (('0 0 0', FLAT), ('300 0 0', TURNED))
            for name, colour in (('frame', 4), ('arm', 1))]),
        'a submodel in pieces': dict(lamps=lamps, main=[(7, '0 0 0', FLAT, '3036.dat'), (4, '-30 -8 -30', FLAT, 'lamps.ldr')])}
    for name, sections in cases.items():
        with subtests.test(name):
            path = write(tmp_path_factory.mktemp('case'), **{'main': sections['main'], **sections})
            parts, lines = placed(path), with_comments(path)
            report = finalize(path, parts=official)['building_steps']
            text = path.read_bytes()
            steps = buildability.check_steps(path.read_text(), buildability.relations(path, official))
            assert (steps['blocked'], steps['loose'], steps['hidden'], report['locked']) == ([], [], [], 0) and steps['largest'] <= 10
            assert placed(path) == parts and len(lines - with_comments(path)) == report['moved']
            if 'lamps' in sections:  # It may fall apart until the plate holds it, so it stays as it is
                assert not report['before']['loose'] and report['moved'] == 0
            elif name.startswith('plates'):  # One step for each layer
                assert report['before']['hidden'] == 4 and report['steps'] == 3 and report['moved'] == 0
            else:  # Only what locks a submodel in moves out of it
                assert report['before']['blocked'] and report['moved'] == ('arm' in sections) and not report['dissolved_submodels']
            again = finalize(path, parts=official)['building_steps']
            assert path.read_bytes() == text and again['before']['blocked'] == 0
    with subtests.test('wings clamped between the plates of a hull'):  # The plate below each comes off; the one above is clamped too
        _, report = make_followable(Path(__file__).parents[1] / 'examples/halcyon/halcyon.mpd', official)
        assert report['before']['blocked'] == 2 and (report['blocked'], report['locked'], report['moved']) == (0, 0, 2)
