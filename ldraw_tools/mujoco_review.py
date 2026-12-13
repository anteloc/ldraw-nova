"""Run one external MuJoCo pass against the frozen review snapshot."""
from __future__ import annotations

import hashlib
import json
import math
import subprocess
import time
from pathlib import Path

from .common import tool_path


def tool_info():
    executable = tool_path('ldraw-mujoco')
    info = dict(path=executable, version=None)
    if executable:
        env = Path(executable).resolve().parent.parent
        for dist in (env / 'lib').glob('python*/site-packages/ldraw_mujoco-*.dist-info'):
            info['version'] = dist.name.removeprefix('ldraw_mujoco-').removesuffix('.dist-info')
            record = dist / 'RECORD'
            if record.is_file():
                info['record_sha256'] = hashlib.sha256(record.read_bytes()).hexdigest()
    return info


def _part(part):
    return f"{part['section']} line {part['line']} ({part.get('comment') or part['reference']}, instance {part['id']})"


def _hold_diagnostic(hold):
    if type(hold['holds']) is not bool or not isinstance(hold['moved_parts'], list):
        raise ValueError('Missing hold verdict')
    if not math.isfinite(hold['held_s']) or hold['held_s'] < 0:
        raise ValueError('Invalid duration in hold report')
    movers = hold['moved_parts']
    if hold['holds']:
        if hold['held_s'] < 5 - 1e-6 or movers or not hold['numerically_valid']:
            raise ValueError('Incomplete or inconsistent five-second hold')
        return None
    detail = (f"{_part(movers[0])} moved {1000*movers[0]['displacement_m']:.2f} mm"
              if movers else f"simulation warnings: {hold.get('warnings')}")
    return dict(code='mujoco.hold', severity='error',
                message=f"Hold failed after {hold['held_s']:.3f} simulated seconds; {detail}.")


def run_check(model, library, shadows, *, full, timeout, tool):
    if not tool['path']:
        raise ValueError('ldraw-mujoco is missing. Install it with ./setup.sh.')
    mode = 'check' if full else 'interference'
    if full and not shadows:
        raise ValueError('The MuJoCo support and hold checks require a connector shadow library.')
    target = model.parent / 'mujoco'
    target.mkdir()
    filename = target / f'{mode}.json'
    args = [tool['path'], mode, model.name, '--library', str(Path(library).resolve())]
    if full:
        for path in shadows:
            args.extend(['--shadow', str(path)])
        args.extend(['--output-dir', 'mujoco'])
    else:
        args.extend(['--report', 'mujoco/interference.json'])
    start = time.monotonic()
    process = subprocess.run(args, cwd=model.parent, capture_output=True, text=True, timeout=timeout)
    if not filename.is_file():
        raise ValueError(f'ldraw-mujoco {mode} returned {process.returncode} without a report: '
                         + (process.stderr or process.stdout).strip()[-1500:])
    data = json.loads(filename.read_text())
    summary = dict(mode=mode, tool=tool, elapsed_s=time.monotonic() - start,
                   report=str(filename.relative_to(model.parent)))
    diagnostics = []
    try:
        # The CLI also returns 1 for execution errors. Require a consistent verdict.
        source = (model.parent / data['source']).resolve()
        stages = data['stages'] if full else {'interference': data}
        pairs = stages['interference']['pairs']
        if not isinstance(pairs, list) or source != model.resolve():
            raise ValueError('Unexpected source or pairs in MuJoCo report')
        failed = 'interference' if pairs else None
        summary['clashes'] = len(pairs)
        for pair in pairs[:3]:
            a, b = pair['parts']
            diagnostics.append(dict(code='mujoco.interference', severity='error',
                message=f"{pair['depth_ldu']} LDU overlap between {_part(a)} and {_part(b)}."))
        if full:
            support = stages['support']
            if type(support['passed']) is not bool:
                raise ValueError('Missing support verdict')
            if not support['passed']:
                failed = failed or 'support'
                diagnostics.append(dict(code='mujoco.support', severity='error', message=f"Support clusters: {support['statuses']}"))
            fixes = data['fixes']
            if fixes:
                fix = fixes[0]
                summary['first_fix'] = fix
                diagnostics[0]['message'] += f" First fix: {fix['action']} {_part(fix['edit'])} by {fix['move_ldu']} LDU."
            if not failed:
                hold = stages['hold']
                diagnostic = _hold_diagnostic(hold)
                summary.update(held_s=hold['held_s'], moved_count=len(hold['moved_parts']))
                if diagnostic:
                    failed = 'hold'
                    diagnostics.append(diagnostic)
            if data['passed'] is not (failed is None) or data['failed_stage'] != failed:
                raise ValueError('Inconsistent staged MuJoCo verdict')
        if process.returncode != int(failed is not None):
            raise ValueError(f'ldraw-mujoco exit {process.returncode} disagrees with {filename.name}')
    except (KeyError, TypeError, IndexError, AttributeError) as exc:
        raise ValueError(f'Invalid ldraw-mujoco {mode} report: {exc}') from exc
    summary.update(passed=failed is None, failed_stage=failed)
    return summary, diagnostics, stages.get('hold')
