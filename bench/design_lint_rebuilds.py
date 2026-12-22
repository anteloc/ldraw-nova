"""Rebuild direct lint suggestions in memory and compare every installed pose."""
import argparse
from copy import deepcopy
import json
from pathlib import Path

import numpy as np

from ldraw_tools.builder import load_plan
from ldraw_tools.common import get_parts, jsonable
from ldraw_tools.workflow import build_checked


def resolved(plan, library):
    _, model, report = build_checked(plan, library)
    assert report['checks_passed'], report['diagnostics']
    return {row['path']: (occ, row['sources'][-1]['section'], row['sources'][-1]['placement'])
            for row, occ in zip(report['source_map'], model.iter_occurrences(), strict=True)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan', type=Path)
    parser.add_argument('build_report', type=Path)
    parser.add_argument('--recommended', action='store_true', help='Check only the jointly selected edits')
    parser.add_argument('--family', help='Limit to one family, e.g. slope-31')
    args = parser.parse_args()
    plan = load_plan(args.plan)
    library = get_parts()
    original = resolved(plan, library)
    report = json.loads(args.build_report.read_bytes())
    groups = []
    for c in report.get('lint', report)['candidates']:
        if args.recommended and not c.get('selected') or args.family and args.family != c.get('family'):
            continue
        if c['status'] not in ('accepted', 'conditional'):
            continue
        assert 'source_review' not in c, 'This control covers direct replacements inside mounted modules'
        ids = [(c['section'], p['id']) for p in c['placements']]
        for edits in groups:
            if all(key not in edits for key in ids):
                break
        else:
            edits = {}
            groups.append(edits)
        edits[ids[0]] = c['replacement']
        edits.update(dict.fromkeys(ids[1:]))

    if args.recommended:
        assert len(groups) == 1, 'Expected one non-empty, non-overlapping selection'
    for number, edits in enumerate(groups, 1):
        trial = deepcopy(plan)
        for section in trial['sections']:
            for step in section['steps']:
                step[:] = [new for e in step if (new := edits.get((section['name'], e['id']), e)) is not None]
        after = resolved(trial, library)
        expected = set()
        untouched = 0
        for path, (before, section, ident) in original.items():
            key = section, ident
            if key in edits and edits[key] is None:
                continue
            expected.add(path)
            occ = after[path][0]
            assert occ.colour == before.colour
            if key not in edits:
                assert (occ.reference, occ.matrix.rows, jsonable(occ.position)) == (
                    before.reference, before.matrix.rows, jsonable(before.position)), path
                untouched += 1
            else:
                recipe = edits[key]
                parent = np.array(before.matrix.rows) @ np.array(before.piece.matrix.rows).T
                delta = np.array(recipe['at']) - jsonable(before.piece.position)
                assert occ.reference == recipe['ref']
                np.testing.assert_allclose(occ.matrix.rows, parent @ recipe['matrix'], atol=1e-6, rtol=0)
                np.testing.assert_allclose(jsonable(occ.position), jsonable(before.position) + parent @ delta,
                                           atol=1e-6, rtol=0)
        assert expected == after.keys()
        print(f'{len(original)} to {len(after)} parts, saving {len(original)-len(after)}')
        suggestions = sum(v is not None for v in edits.values())
        print(f'Batch {number}: {suggestions} suggestions, {untouched} unchanged occurrences', flush=True)


if __name__ == '__main__':
    main()
