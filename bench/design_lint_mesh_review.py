"""Replay the two Copper Bean neighbourhoods in the revised lint evaluation."""
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

from ldraw_tools.common import library_path, tool_path


def placed(part):
    values = [1, part['colour'], *part['at'], *np.ravel(part['matrix']), part['ref']]
    return ' '.join(map(str, values))


def main():
    executable = tool_path('ldraw-mujoco')
    if not executable:
        raise SystemExit('The material review requires ldraw-mujoco in bin/ or on PATH')
    with gzip.open('bench/design-lint/design-lint-policy-evidence.json.gz', 'rt') as source:
        model = next(m for m in json.load(source)['models'] if m['input'] == 'examples/copper-bean/copper-bean.mpd')
    original = Path(model['input']).read_bytes()
    if hashlib.sha256(original).hexdigest() != model['sha256']:
        raise ValueError('Copper Bean differs from the policy study')
    lines = original.decode('utf-8').splitlines()
    occurrences = model['occurrences']
    with TemporaryDirectory() as work:
        for number in (1, 166):
            candidate = model['candidates'][number - 1]
            copy, = candidate['study']['copies']
            left, right = [occurrences[str(i)] for i in copy['members']]
            neighbours = {row['peer'] for row in copy['before']} | {hit['peer'] for hit in candidate['study']['vetoes']}
            peers = [occurrences[str(i)] for i in sorted(neighbours)]

            # Recover the installed parent frame from the first member's local and world poses.
            line = lines[left['line'] - 1].split()
            rotation = np.array(left['matrix']) @ np.array(line[5:14], float).reshape(3, 3).T
            replacement = dict(candidate['replacement'])
            replacement['at'] = left['at'] + rotation @ (np.array(replacement['at']) - np.array(line[2:5], float))
            replacement['matrix'] = rotation @ replacement['matrix']

            for state, members in [('before', [left, right]), ('after', [replacement])]:
                path = Path(work) / f'mesh-{number}-{state}.mpd'
                report = path.with_suffix('.json')
                path.write_text('0 FILE study.ldr\n0 Local clearance sample\n'
                                + '\n'.join(map(placed, members + peers)) + '\n0 NOFILE\n')
                result = subprocess.run([executable, 'interference', str(path), '--report', str(report),
                                         '--library', str(library_path())], capture_output=True, text=True)
                if result.returncode not in (0, 1) or not report.is_file():
                    raise RuntimeError(result.stderr or result.stdout)
                evidence = json.loads(report.read_text())
                print(f"{path.stem}: {len(evidence['pairs'])} penetrating pairs above {evidence['tolerance_ldu']} LDU")


if __name__ == '__main__':
    main()
