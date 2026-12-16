"""Time fresh CLI processes on the design-lint corpus, retaining counts and verifying MPD bytes."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time

EXAMPLES = Path(__file__).resolve().parents[1] / 'examples'
PLANS = dict(porch='building-fittings/porch/scene.plan.json', battlement='building-fittings/battlement/scene.plan.json',
             market='archive/building-atlas/details/market-stall/scene.plan.json', stairs='7893-boarding-stairs/scene.plan.json',
             pickup='archive/vehicle-atlas/pickup/scene.plan.json', boombox='boombox/boombox.plan.json',
             copper='copper-bean/copper-bean.plan.json')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checkout', type=Path, default=EXAMPLES.parent)
    parser.add_argument('--absolute-control', type=Path)
    parser.add_argument('--models', nargs='+', choices=[*PLANS, 'absolute'], default=list(PLANS))
    parser.add_argument('--rounds', type=int, default=1, help='repeat each model, alternating command order')
    args = parser.parse_args()
    if args.rounds < 1:
        parser.error('--rounds must be positive')
    if 'absolute' in args.models and not args.absolute_control:
        parser.error('absolute needs --absolute-control PLAN')
    with tempfile.TemporaryDirectory() as work:
        for name in args.models:
            plan = args.absolute_control.resolve() if name == 'absolute' else EXAMPLES / PLANS[name]
            expected_hash = expected_validation = expected_counts = None
            for number in range(args.rounds):
                modes = ('no-lint', 'build', 'lint') if number % 2 == 0 else ('lint', 'build', 'no-lint')
                for mode in modes:
                    target = Path(work) / f'{name}-{number}-{mode}.mpd'
                    cmd = ['build', str(plan), '--output', str(target)] if mode != 'lint' else ['lint', str(plan)]
                    if mode == 'no-lint':
                        cmd.append('--no-lint')
                    start = time.perf_counter()
                    result = subprocess.run([sys.executable, '-m', 'ldraw_tools.cli', *cmd], cwd=args.checkout,
                                            stdout=subprocess.PIPE, check=True)
                    seconds = time.perf_counter() - start
                    report = json.loads(result.stdout)
                    if mode == 'lint':
                        assert report['validation']['checks_passed'] and not report['budget_exhausted']
                        lint = report
                    else:
                        assert report['checks_passed']
                        digest = hashlib.sha256(target.read_bytes()).hexdigest()
                        validation = {k: v for k, v in report.items() if k not in ('output', 'lint')}
                        if expected_hash is None:
                            expected_hash, expected_validation = digest, validation
                        assert (digest, validation) == (expected_hash, expected_validation)
                        lint = report.get('lint', {})
                    counts = lint.get('counts')
                    if mode != 'no-lint':
                        assert counts is not None, lint
                        if expected_counts is None:
                            expected_counts = counts
                        assert counts == expected_counts
                    print(json.dumps(dict(model=name, mode=mode, round=number+1, seconds=round(seconds, 3),
                                          counts=counts, coverage=lint.get('coverage'), mpd_sha256=expected_hash)), flush=True)


if __name__ == '__main__':
    main()
