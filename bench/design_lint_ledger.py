"""Reproduce the revised candidate CSV from the seven saved benchmark reports."""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reports', type=Path, help='Directory containing final-0.json through final-6.json')
    args = parser.parse_args()
    with gzip.open('bench/design-lint/design-lint-policy-evidence.json.gz', 'rt') as source:
        models = json.load(source)['models']
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['model', 'number', 'section', 'first', 'second', 'replacement', 'colour', 'copies',
                     'old_status', 'old_reason', 'status', 'reason', 'caveats'])
    for i, model in enumerate(models):
        path = Path(model['input'])
        if hashlib.sha256(path.read_bytes()).hexdigest() != model['sha256']:
            raise ValueError(f'Input differs from the policy study: {path}')
        report = json.loads((args.reports / f'final-{i}.json').read_text())
        if not report['validation']['checks_passed'] or report['budget_exhausted']:
            raise ValueError(f'Incomplete benchmark report for {path}')
        # The frozen policy study covered rectangular pairs only.
        pairs = (c for c in report['candidates'] if len(c['placements']) == 2
                 and c.get('rule', 'design.merge-rectangular') == 'design.merge-rectangular')
        for old, new in zip(model['candidates'], pairs, strict=True):
            placements = [dict(p, file=str(Path(p['file']).resolve().relative_to(Path.cwd())))
                          for p in new['placements']]
            if old['placements'] != placements or old['replacement'] != new['replacement']:
                raise ValueError(f"Candidate {old['number']} in {path} differs from the policy study")
            first, second = [p.get('pointer', p.get('line')) for p in placements]
            writer.writerow([path.as_posix(), old['number'], new['section'], first, second,
                             new['replacement']['ref'], new['replacement']['colour'], new['affected_copies'],
                             old['status'], old['reason'], new['status'], new['reason'], ' '.join(new.get('caveats', []))])


if __name__ == '__main__':
    main()
