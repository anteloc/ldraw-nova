"""Locate every mover in its assembled pose and render persistent diagnostic boards."""
from __future__ import annotations

import hashlib
import json
import shlex
import shutil
import subprocess
from pathlib import Path
from tempfile import mkdtemp

from .common import atomic_write, normalized, tool_path
from .document import source_blocks
from .external import cad_source


def _flatten(model, imported, movers):
    """One type-1 placement per physical occurrence, including repeated submodels."""
    blocks = source_blocks(model)
    local_parts = {ref: body for ref, body in blocks.items() if ref.endswith('.dat')}
    lines = ['0 FILE hold-inspection.ldr', '0 Assembled pose for MuJoCo hold inspection']
    selected = {}
    aliases = imported['reference_aliases']
    for occ in imported['occurrences']:
        identity = occ['id']
        ref = aliases.get(normalized(occ['reference']), occ['reference'])
        if identity.split('/')[-1] == 'inline':
            parent = normalized(occ['source_path'][-1]['section'])
            local_parts[normalized(ref)] = [(i, s) for i, s in blocks[parent] if s.split()[:1] != ['1']]
        values = [*occ['position_ldu'], *(v for row in occ['matrix_ldraw'] for v in row)]
        lines.append('1 7 ' + ' '.join(str(v) for v in values) + ' ' + ref)
        if identity in movers:
            if identity in selected or normalized(movers[identity]['reference']) != normalized(occ['reference']):
                raise ValueError(f'Ambiguous MuJoCo mover {identity}')
            selected[identity] = len(lines)
    if set(selected) != set(movers):
        raise ValueError('Could not map mover IDs: ' + ', '.join(sorted(set(movers) - set(selected))))
    for ref, body in local_parts.items():
        lines.append('0 FILE ' + ref)
        lines.extend(line for _, line in body)
    lines.append('0 NOFILE')
    return '\n'.join(lines) + '\n', selected


def make_boards(model, hold, library, shadows, root, *, renders, timeout):
    imported = json.loads((model.parent / 'mujoco/import.json').read_text())
    digest = hashlib.sha256(model.read_bytes()).hexdigest()
    if imported['source_sha256'] != digest:
        raise ValueError('Hold import and reviewed model hashes differ')
    movers = {part['id']: part for part in hold['moved_parts']}
    if not movers or len(movers) != len(hold['moved_parts']):
        raise ValueError('Hold report has empty or duplicate mover IDs')
    flat, selected = _flatten(model, imported, movers)
    if root.is_symlink():
        raise ValueError('Hold board output must be a real xray directory')
    root.mkdir(exist_ok=True, parents=True)
    label = f'hold-failure-{digest[:12]}-'
    first = Path(mkdtemp(prefix=label, dir=root))
    shutil.copyfile(model, first / 'checked.mpd')
    shutil.copyfile(model.parent / 'mujoco/check.json', first / 'check.json')
    model_path = first / 'assembled.mpd'
    atomic_write(model_path, flat)
    # Materialize embedded DATs for LeoCAD. Root placement lines stay in order.
    prepared, board_library, _ = cad_source(model_path, library, first)
    all_movers = 'line:' + ','.join(str(n) for n in selected.values())
    layers = [dict(layer='recolour', select=all_movers, colour=26),
              dict(layer='highlight', select=all_movers), dict(layer='ghost')]
    overview = dict(label='Reported movers in the assembled model', view='home', layers=layers)
    closeups = []
    records = []
    for identity, n in selected.items():
        part = movers[identity]
        displacement = 1000 * part['displacement_m']
        title = f"{identity} {part['reference']} | {part['section']}:{part['line']} | {displacement:.2f} mm"
        if part.get('comment'):
            title += ' | ' + part['comment']
        closeups.append(dict(label=title[:180], view='home', layers=[
            *layers, dict(layer='closeup', select=f'line:{n}', margin=2)]))
        records.append(dict(**part, inspection_line=n, displacement_mm=displacement))
    atomic_write(first / 'movers.json', json.dumps(dict(model_sha256=digest, held_s=hold['held_s'],
                                                        movers=records), indent=2))
    boards = []
    for start in range(0, len(closeups), 11):
        out = first if start == 0 else Path(mkdtemp(prefix=label, dir=root))
        panels = [overview, *closeups[start:start + 11]]
        recipe = dict(source=str(prepared), title='Parts that moved during the hold', panels=panels,
                      legend=[f"Intermediate revision {digest[:12]} | hold stopped at {hold['held_s']:.3f} s",
                              'Magenta parts exceeded the displacement tolerance.'])
        recipe_path = out / 'hold.recipe.json'
        atomic_write(recipe_path, json.dumps(recipe, indent=2))
        command = [tool_path('ldraw-xray') or 'ldraw-xray', 'board', 'run', str(recipe_path),
                   '--library', str(board_library), '--output', str(out), '--force']
        for shadow in shadows:
            command.extend(['--shadow', str(shadow)])
        board = dict(recipe=str(recipe_path), movers=str(first / 'movers.json'), replay=shlex.join(command),
                     status='prepared')
        boards.append(board)
        if renders:
            try:
                result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
                if result.returncode:
                    raise ValueError((result.stderr or result.stdout).strip()[-1500:])
                manifest = json.loads((out / 'manifest.json').read_text())
                counts = [next((layer.get('count') for layer in panel['layers'] if layer['layer'] == 'highlight'), None)
                          for panel in manifest['panels']]
                if counts != [len(movers)] * len(panels) or not (out / 'mosaic.png').stat().st_size:
                    raise ValueError('Rendered highlights did not cover the reported movers')
                notes = [note for panel in manifest['panels'] for note in panel['notes']]
                if any('matched nothing' in note or note.startswith('Bounds skip') for note in notes):
                    raise ValueError('Incomplete xray selection or geometry: ' + '; '.join(notes))
                board.update(status='rendered', mosaic=str(out / 'mosaic.png'))
            except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
                board.update(status='failed', error=str(exc))
    return boards
