"""Use the installed CAD renderers with argument lists, timeouts and unique files."""
from __future__ import annotations

import subprocess
import math
import csv
import hashlib
from itertools import product
import re
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from .common import tool_path


RENDER_SIZE = (1600, 1200)
# The side views look 5 degrees down: LeoCAD hides seams on a wall seen exactly head-on.
TILT = 0.09
VIEW_DIRECTIONS = {'home': (1, -1, -1), 'front': (0, -TILT, -1), 'back': (0, -TILT, 1),
                   'left': (-1, -TILT, 0), 'right': (1, -TILT, 0), 'top': (0, -1, 0), 'bottom': (0, 1, 0)}


def view_camera(bounds, view, size=RENDER_SIZE, *, fov=30, margin=1.06):
    """LeoCAD arguments that fit the box of ``bounds`` to an image of ``size`` pixels.

    The box is that of the whole model, so the frame stays the same in every build step.
    """
    low, high = (np.array([getattr(corner, axis) for axis in 'xyz'], float) for corner in (bounds.min, bounds.max))
    corners = np.array(list(product(*zip(low, high)))) - (low + high) / 2
    toward = np.array(VIEW_DIRECTIONS[view], float)
    toward /= np.linalg.norm(toward)
    up = np.array({'top': (0, 0, 1), 'bottom': (0, 0, -1)}.get(view, (0, -1, 0)), float)
    right = np.cross(-toward, up)
    right /= np.linalg.norm(right)
    slope = math.tan(math.radians(fov / 2)) / margin  # LeoCAD's field of view is the vertical one.
    target, distance = (low + high) / 2, 1.0
    for axis, limit in ((right, slope * size[0] / size[1]), (np.cross(right, -toward), slope)):
        # Nearer corners look larger. These are the two corner rays that bound the box on this axis.
        depth = corners @ toward * limit
        one, other = max(corners @ axis + depth), max(depth - corners @ axis)
        target = target + axis * (one - other) / 2
        distance = max(distance, (one + other) / 2 / limit)
    return ['--fov', str(fov), '--camera-position-ldraw', *map(str, (*(target + toward * distance), *target, *up))]


def view_size(bounds, view, longest=RENDER_SIZE[0]):
    """An image shape that suits the model in this view, no narrower than 1:2."""
    x, y, z = (getattr(bounds.max, axis) - getattr(bounds.min, axis) for axis in 'xyz')
    if view == 'home':
        across, tall = (x + z) / math.sqrt(2), y * math.sqrt(2 / 3) + (x + z) / math.sqrt(6)
    else:
        across, tall = {'top': (x, z), 'bottom': (x, z), 'left': (z, y), 'right': (z, y)}.get(view, (x, y))
    shape = min(2.0, max(0.5, across / max(tall, 1e-6)))
    return (longest, round(longest / shape)) if shape >= 1 else (round(longest * shape), longest)


def render_steps(path, library, outdir, *, steps, views=("home", "back"), timeout=90, bounds=None):
    """Render actual nonempty source steps, including a final unterminated step.

    Uses the same LeoCAD switches as ldraw-render-steps.sh, with argument lists,
    fresh output files and the embedded-DAT adapter used by normal rendering.
    """
    if not steps or steps != sorted(set(steps)) or any(n < 1 for n in steps):
        raise ValueError('Step numbers must be distinct positive numbers in order')
    if not views or len(set(views)) != len(views) or any(v not in
            {'home', 'front', 'back', 'left', 'right', 'top', 'bottom'} for v in views):
        raise ValueError('Choose distinct supported viewpoints')
    outdir = Path(outdir).resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    images = []
    with TemporaryDirectory(prefix='.steps-', dir=outdir) as temp:
        prepared, lib, _ = cad_source(path, library, temp)
        for view in views:
            target = Path(temp)/f'{view}.png'
            camera = view_camera(bounds, view, (1000, 750)) if bounds is not None else ['--viewpoint',view]
            result = subprocess.run([tool_path('leocad') or 'leocad', '-l', str(lib), '-i', str(target),
                '--from', str(min(steps)), '--to', str(max(steps)), *camera,
                '-w', '1000', '-h', '750', '--aa-samples', '4', '--shading', 'full',
                '--highlight', '--no-fade-steps', '--line-width', '1', str(prepared)],
                capture_output=True, text=True, timeout=timeout)
            if result.returncode:
                raise ValueError(f'LeoCAD step rendering failed: {result.stdout}\n{result.stderr}')
            found = {}
            for candidate in Path(temp).glob(view+'*.png'):
                match = re.fullmatch(re.escape(view)+r'(\d+)\.png', candidate.name)
                if match:
                    found[int(match[1])] = candidate
                elif candidate == target and len(steps) == 1:
                    found[steps[0]] = candidate
            if any(n not in found for n in steps):
                raise ValueError(f'LeoCAD did not render every requested {view} step')
            for number in steps:
                name = f'step-{number:03}-{view}.png'
                found[number].replace(outdir/name)
                images.append(dict(step=number, view=view, file=name))
    return images


def cad_source(path, library, temp):
    """Materialize embedded DAT definitions for LeoCAD without modifying source.

    LeoCAD's MPD loader treats inline DAT geometry as model contents and can omit
    those parts in snapshots/CSV. Give it a minimal ordinary library instead.
    """
    from .document import parse_source, section_table, is_part, source_blocks
    from .common import get_parts, normalized, atomic_write
    from ldraw import Piece
    path,library,temp=Path(path).resolve(),Path(library).resolve(),Path(temp)
    if path.suffix.casefold() not in {".mpd",".ldr"}:
        return path,library,{}
    model=parse_source(path)
    table=section_table(model)
    embedded=[s for s in table.values() if is_part(s)]
    if not embedded:
        return path,library,{}
    digest=hashlib.sha256(path.read_bytes()).hexdigest()[:16]
    renames={normalized(s.name):f"nova-{digest}-{i:03d}.dat" for i,s in enumerate(embedded)}
    parts=get_parts(library)
    mini=temp/'library';mini.mkdir()
    (mini/'parts').mkdir();(mini/'p').mkdir()
    config=next(p for p in library.iterdir() if p.name.casefold()=='ldconfig.ldr')
    (mini/'LDConfig.ldr').symlink_to(config)
    seen=set();index={}

    def include(code):
        code=normalized(code).removesuffix('.dat')
        if code in seen or code+'.dat' in table:
            return
        seen.add(code)
        part=parts.find_part(code=code)
        if part is None:
            raise ValueError(f"Cannot render: unresolved library dependency {code}.dat")
        source=part.path.resolve()
        relative=source.relative_to(library)
        destination=mini/relative
        destination.parent.mkdir(parents=True,exist_ok=True)
        if not destination.exists():destination.symlink_to(source)
        if relative.parent==Path('parts'):
            index[relative.name]=part.description
        for obj in part.objects:
            if isinstance(obj,Piece):include(obj.reference)

    for sub in table.values():
        for p in sub.pieces:
            if normalized(p.reference) not in table:include(p.reference)
    blocks=source_blocks(path)
    if not blocks:
        raise ValueError("Embedded DAT rendering requires MPD FILE blocks")

    def rewritten(sub):
        result=[]
        for _,line in blocks[normalized(sub.name)]:
            tokens=line.split(None,14)
            if tokens[:2]==['0','Name:'] and is_part(sub):
                line='0 Name: '+renames[normalized(sub.name)]
            elif tokens[:1]==['1'] and len(tokens)==15 and normalized(tokens[14]) in renames:
                line=' '.join(tokens[:14])+' '+renames[normalized(tokens[14])]
            result.append(line)
        return result
    lines=[]
    if is_part(model):
        wrapper='nova-cad-root.ldr'
        while normalized(wrapper) in table:wrapper='_'+wrapper
        lines.extend(['0 FILE '+wrapper,'0 Embedded part preview',
                      '1 7 0 0 0 1 0 0 0 1 0 0 0 1 '+renames[normalized(model.name)]])
    for sub in table.values():
        body=rewritten(sub)
        if is_part(sub):
            filename=renames[normalized(sub.name)]
            atomic_write(mini/'parts'/filename,'\r\n'.join(body)+'\r\n')
            index[filename]=sub.description or sub.name
        else:
            lines.extend(['0 FILE '+sub.name,*body])
    lines.append('0 NOFILE')
    prepared=temp/'leocad-source.mpd'
    atomic_write(prepared,'\r\n'.join(lines)+'\r\n')
    atomic_write(mini/'parts.lst','\n'.join(f'{name} {title}' for name,title in sorted(index.items()))+'\n')
    return prepared,mini,{new:table[old].name for old,new in renames.items()}


def restore_bom_names(path, names):
    if not names:return
    with Path(path).open(newline='',encoding='utf-8-sig') as f:
        reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
    for row in rows:
        row['Part ID']=names.get(row['Part ID'],row['Part ID'])
    with Path(path).open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(rows)


def compare_bom(model,parts,csv_path):
    from collections import Counter
    from .common import normalized
    from .document import physical_context
    model,parts=physical_context(model,parts)
    expected=Counter()
    for row in model.bill_of_materials(parts=parts):
        expected[(normalized(row.part).removesuffix('.dat'),row.colour_code)]+=row.quantity
    actual=Counter()
    with Path(csv_path).open(newline='',encoding='utf-8-sig') as f:
        reader=csv.DictReader(f)
        if not {'Part ID','Color Code','Quantity'}.issubset(reader.fieldnames or []):
            raise ValueError('CSV must be a LeoCAD BOM with Part ID, Color Code, Quantity columns')
        for row in reader:
            quantity=int(row['Quantity'])
            if quantity<0:raise ValueError('BOM quantities must be nonnegative')
            actual[(normalized(row['Part ID']).removesuffix('.dat'),int(row['Color Code']))]+=quantity
    differences=[dict(part=part+'.dat',colour=colour,python=expected[(part,colour)],leocad=actual[(part,colour)])
                 for part,colour in sorted(expected.keys()|actual.keys()) if expected[(part,colour)]!=actual[(part,colour)]]
    return dict(matches=not differences,physical_placements=sum(expected.values()),leocad_placements=sum(actual.values()),differences=differences)


def cad_check(path, library, *, timeout=90):
    with TemporaryDirectory(prefix="ldraw-check-") as temp:
        render(path, library, temp, views=("home",), timeout=timeout)
        return dict(tool="LeoCAD", passed=True, snapshot_created=True, bom_created=True,
                    note="Import/export smoke test; Python diagnostics provide syntax/reference checks. Temporary artifacts removed after checking.")


def prepare_glb(path, library, output, parts, *, timeout=180):
    converter = tool_path("mpd2glb.sh")
    if not converter:
        raise ValueError("scripts/mpd2glb.sh is missing from the project checkout.")
    output = Path(output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".glb-", dir=output.parent) as temp:
        descriptions = Path(temp) / "descriptions.tsv"
        descriptions.write_text("".join(f"{code}.dat\t{description}\n" for code, description in parts.by_code.items()), encoding="utf-8")
        target = Path(temp) / output.name
        command = [converter, "-l", str(library), "-c", "draco", "--descriptions", str(descriptions),
                   "--map-color", "16,Pearl_Dark_Grey", "-o", str(target), str(Path(path).resolve())]
        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
        if result.returncode or not target.exists():
            raise ValueError(f"GLB conversion failed: {result.stdout}\n{result.stderr}")
        target.replace(output)
    return dict(output=str(output), log=(result.stdout + "\n" + result.stderr)[-8000:],
                note="Preview maps unresolved colour 16 to Pearl Dark Grey. In source, 16 means inherited current colour. MPD remains authoritative.")


RENDER_JOBS = 4  # independent LeoCAD processes; each writes its own temporary file


def flat_camera(target, toward, up, height):
    """LeoCAD arguments for a picture without perspective, ``height`` LDU tall and centred on ``target``."""
    eye = np.asarray(target, float) + np.asarray(toward, float) * height / 2 / math.tan(math.radians(5))
    return ['--orthographic', '--fov', '10', '--camera-position-ldraw', *map(str, (*eye, *target, *up))]


def leocad_image(source, library, target, size, camera, *, timeout=90, samples=4, shading='full', line_width=1):
    """One LeoCAD picture of a prepared source, in nova's look."""
    result = subprocess.run([tool_path("leocad") or "leocad", "-l", str(library), "-i", str(target), "-w", str(size[0]),
                             "-h", str(size[1]), "--aa-samples", str(samples), "--shading", shading, "--line-width", str(line_width),
                             "--no-highlight", "--no-fade-steps", str(source), *camera],
                            capture_output=True, text=True, timeout=timeout)
    if result.returncode or not Path(target).exists():
        raise ValueError(f"LeoCAD render failed: {result.stdout}\n{result.stderr}")
    return target


def leocad_parts(source, library, target, *, timeout=90):
    """LeoCAD's parts list of a prepared source, as CSV."""
    result = subprocess.run([tool_path("leocad") or "leocad", "-l", str(library), "-csv", str(target), str(source)],
                            capture_output=True, text=True, timeout=timeout)
    if result.returncode or not Path(target).exists():
        raise ValueError(f"LeoCAD BOM failed: {result.stdout}\n{result.stderr}")
    return target


def render(path, library, outdir, *, views=("home", "top", "front"), timeout=90, bounds=None):
    from concurrent.futures import ThreadPoolExecutor
    outdir = Path(outdir).resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    if any(view not in {"home", "front", "back", "left", "right", "top", "bottom"} for view in views):
        raise ValueError(f"Unknown view in {list(views)}")
    # Unique temporary outputs ensure an old artifact cannot make a failed run pass.
    with TemporaryDirectory(prefix=".render-", dir=outdir) as temp:
        path,library,embedded_names=cad_source(path,library,temp)
        source = str(Path(path).resolve())

        def image(view):
            target = Path(temp) / f"{view}.png"
            size = RENDER_SIZE if bounds is None else view_size(bounds, view)
            camera = ["--viewpoint", view] if bounds is None else view_camera(bounds, view, size)
            return leocad_image(source, library, target, size, camera, timeout=timeout)

        with ThreadPoolExecutor(max_workers=RENDER_JOBS) as pool:
            images = [pool.submit(image, view) for view in views]
            listed = pool.submit(leocad_parts, source, library, Path(temp) / "leocad-bom.csv", timeout=timeout)
            targets = [job.result() for job in images]
            bom = listed.result()
        results = []
        for target in targets:
            destination = outdir / target.name
            target.replace(destination)
            results.append(str(destination))
        restore_bom_names(bom,embedded_names)
        bom.replace(outdir / bom.name)
    return dict(images=results, bom=str(outdir / "leocad-bom.csv"), embedded_definitions_materialized=len(embedded_names),
                visual_review="required: open and inspect the images")
