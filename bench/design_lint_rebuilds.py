"""Rebuild disjoint groups of Copper Bean suggestions in memory and compare every installed pose."""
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
    args = parser.parse_args()
    plan = load_plan(args.plan)
    library = get_parts()
    original = resolved(plan, library)
    groups = []
    for c in json.loads(args.build_report.read_bytes())['lint']['candidates']:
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
        edits[ids[0]], edits[ids[1]] = c['replacement'], None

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
        print(f'Batch {number}: {len(edits)//2} suggestions, {untouched} unchanged occurrences', flush=True)


if __name__ == '__main__':
    main()
