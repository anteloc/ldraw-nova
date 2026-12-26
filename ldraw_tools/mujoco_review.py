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


def _name(part):
    """The section and placement to edit: 'roof.ldr p12'."""
    identity, found, _ = (part.get('comment') or '').partition(':')
    return f"{part['section']} {identity}" if found else f"{part['section']} line {part['line']}"


def _clashes(pairs):
    """One error per pair of part codes, the deepest first, so that one mistake made 26 times reads as one."""
    kinds = {}
    for pair in sorted(pairs, key=lambda p: -p['depth_ldu']):
        kinds.setdefault(tuple(sorted(p['reference'] for p in pair['parts'])), []).append(pair)
    for same in kinds.values():
        a, b = same[0]['parts']
        more = f" ({len(same)} such pairs, this is the deepest)" if len(same) > 1 else ''
        yield dict(code='mujoco.interference', severity='error', count=len(same),
                   message=f"{a['reference']} and {b['reference']} overlap by {same[0]['depth_ldu']} LDU{more}; "
                           f"moving the first by {same[0]['push_ldu']} LDU clears it.",
                   placements=[dict(path=_name(p), part=p['reference']) for p in (a, b)])


def _loose(support):
    """One error per group of parts that nothing holds, with the move that seats it when one is known."""
    for group in support['clusters']:
        if group['status'] in ('main', 'grounded'):
            continue
        seat = f"; move it by {group['move_ldu']} LDU onto {_name(group['seat_on'])}" if group.get('seat_on') else ''
        yield dict(code='mujoco.support', severity='error',
                   message=f"{group['status']}: no stud, pin or hinge joins this group of {group['size']} to the model{seat}.",
                   placements=[dict(path=_name(group['edit']), part=group['edit']['reference'])])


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
        args.extend(['--all', '--output-dir', 'mujoco'])  # All stages: buildability.py needs their data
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
        diagnostics.extend(_clashes(pairs))
        if full:
            support = stages['support']
            if type(support['passed']) is not bool:
                raise ValueError('Missing support verdict')
            if not support['passed']:
                failed = failed or 'support'
                summary['groups'] = support['statuses']
                diagnostics[:0] = _loose(support)  # first: a group out of place also causes clashes
            fixes = data['fixes']
            if fixes:
                summary['fixes'] = [f"{fix['action']} {_name(fix['edit'])} ({fix['edit']['reference']}) by {fix['move_ldu']} LDU"
                                    for fix in fixes[:12]]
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
    return summary, diagnostics, stages.get('hold') if failed in (None, 'hold') else None
