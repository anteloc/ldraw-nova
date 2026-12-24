"""The pneumatic press's hoses must be smooth and clear, and its rigid parts one group."""

import numpy as np

from ldraw_tools.builder import build_plan, load_plan
from ldraw_tools.collision import oriented_box
from ldraw_tools.common import ROOT
from ldraw_tools.connectivity import inspect_connections
from ldraw_tools.geometry import analyze_geometry

EXAMPLE = ROOT / 'examples/pneumatic-press'
TUBE_RADIUS = 5            # LS23 cross-section; LS22 end sleeves are r=6 and 16 LDU long
MIN_BEND_RADIUS = 15
END_ZONE = 30              # hoses leave the valve side by side; spacing there is set by its nozzles


def posed_hoses(text):
    """{posed part: [(position, matrix, ref)]} in file order."""
    parts, current = {}, None
    for line in text.replace('\r', '').splitlines():
        if line.startswith('0 FILE '):
            current = line[7:].strip() if '-flex-' in line else None
            if current:
                parts[current] = []
        elif current and line.startswith('1 '):
            f = line.split()
            parts[current].append((np.array(f[2:5], float), np.array(f[5:14], float).reshape(3, 3), f[14]))
    return [parts[k] for k in sorted(parts)]


def centreline(segments):
    points = np.array([p for p, _, _ in segments])
    keep = np.r_[True, np.linalg.norm(np.diff(points, axis=0), axis=1) > 1e-6]
    return points[keep]


def test_the_press_builds_as_reviewed_with_smooth_and_clear_hoses(official):
    text, model, diagnostics = build_plan(load_plan(EXAMPLE / 'press.plan.json'), official)
    report = analyze_geometry(model, official, contacts='all', output_limit=5000)
    assert not [d for d in diagnostics if d['severity'] == 'error']
    assert text.encode() == (EXAMPLE / 'press.mpd').read_bytes()
    assert report['occurrence_count'] == 41
    instances = {i['index']: i['part'] for i in report['instances']}
    singles = sorted(instances[g[0]] for g in report['optimistic_components'] if len(g) == 1)
    # Reviewed pump sockets and cylinder eyes now join the complete rigid structure.
    assert report['optimistic_component_count'] == 4
    assert singles == ['press-hoses-flex-01.dat',
                       'press-hoses-flex-02.dat', 'press-hoses-flex-03.dat']
    hoses = [centreline(s) for s in posed_hoses((EXAMPLE / 'hoses.mpd').read_text())]
    for points in hoses:
        chords = np.diff(points, axis=0)
        lengths = np.linalg.norm(chords, axis=1)
        units = chords / lengths[:, None]
        turn = np.arccos(np.clip((units[1:] * units[:-1]).sum(1), -1, 1))
        radius = np.where(turn > 1e-9, (lengths[1:] + lengths[:-1]) / 2 / np.maximum(turn, 1e-12), np.inf)
        assert radius.min() >= MIN_BEND_RADIUS
    inner = []
    for points in hoses:
        run = np.r_[0, np.cumsum(np.linalg.norm(np.diff(points, axis=0), axis=1))]
        inner.append(points[(run > END_ZONE) & (run < run[-1] - END_ZONE)])
    for a in range(len(inner)):
        for b in range(a + 1, len(inner)):
            gap = np.linalg.norm(inner[a][:, None] - inner[b][None], axis=2).min()
            assert gap >= 2 * TUBE_RADIUS, (a, b, gap)
    occurrences = inspect_connections(model, official).occurrences
    boxes = [oriented_box(o) for o in occurrences if '-flex-' not in o.occurrence.part_code]
    for points in inner:
        for centre, rotation, half in filter(None, boxes):
            local = (points - centre) @ rotation
            assert not np.any(np.all(np.abs(local) < half, axis=1))
