"""Small controlled experiments for the connector and support policy report."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ldraw import Model, Piece, Vector

from bench.design_lint_policy import incident, inspect_sites, interface, rule, run
from ldraw_tools.builder import rotation
from ldraw_tools.common import get_parts
from ldraw_tools.connectivity import inspect_connections


def deck(angle, later, bridge):
    def row(name, ref, at):
        return dict(id=name, ref=ref, at=at, colour=4)

    plates = [row('a', '3023b.dat', [0, 0, -10]), row('b', '3023b.dat', [0, 0, 10])]
    cap = [row('cap', '3003.dat', [0, -24, 0])] if bridge else []
    steps = [plates, cap] if later else [plates + cap]
    mount = dict(row('deck', 'deck.ldr', [0, 0, 0]), matrix=rotation('z', angle).rows)
    return dict(author='Study', version=1, sections=[
        dict(name='main.ldr', description='Mounted deck', steps=[[mount]]),
        dict(name='deck.ldr', description='Deck', steps=steps)])


def support_controls():
    controls = [('upright', 0, False, True), ('sideways', 90, False, True),
                ('later', 90, True, True), ('independent', 90, False, False)]
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / 'deck.plan.json'
        for name, angle, later, bridge in controls:
            path.write_text(json.dumps(deck(angle, later, bridge)))
            candidate, = run(path, {'all'})['candidates']
            copy, = candidate['study']['copies']
            assert not copy['issues'] and not candidate['study']['vetoes']
            assert not copy['support']['shared']
            assert copy['support']['global'] == bridge
            assert copy['support']['plain_confirmed'] == (bridge and not later)
            assert copy['support']['finished'] == bridge
            print(name, len(copy['before']), len(copy['after']), copy['support'])


def offset_control():
    library = get_parts()
    regular = rule.profiles()

    def sites(upper):
        pieces = [Piece.place(code + '.dat', colour=4, position=Vector(*at))
                  for code, at in [('3003', (0, 0, 0)), *upper]]
        scene = inspect_connections(Model.from_pieces(pieces, name='control.ldr'), library)
        contacts = incident(rule.connection_contacts(scene))
        members = scene.occurrences[1:]
        return inspect_sites(members, contacts, regular, {o.index for o in members})

    before = sites([('3023b', (0, -8, -10)), ('3023b', (0, -8, 10))])
    for offset in (0, 0.1):
        after = sites([('3022', (offset, -8, 0))])
        issues = interface(before, after)
        assert len(before) == len(after) == 4
        assert 'sites_changed' not in issues
        assert ('occupied_pose_changed' in issues) == bool(offset)
        assert ('residual_changed' in issues) == bool(offset)
        print('offset', offset, len(before), len(after), issues)


if __name__ == '__main__':
    support_controls()
    offset_control()
