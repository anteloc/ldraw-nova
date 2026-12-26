"""What the sheets of a finished model share. Nothing needs a change here."""
import hashlib
import json
import math
from collections import Counter
from dataclasses import replace
from pathlib import Path

from x2cad import bricks as b, drafting as d

CENTIMETRES = 0.04  # In one LDU
MAGENTA = "#FF00FF"  # Marks misplaced parts: no brick has this colour
WORK_TIME, MISPLACED, BUILDABLE = "--:--", "-- OF --", "--%"  # `ldraw-agent deliver` writes the real ones


def from_corner(file, name=None):
    """The model moved to count whole studs from its front left corner, and plates from its lowest point."""
    parts = b.model(file, name=name)
    low, high = b.bounds(parts)
    ends = [end for part in parts for end in b.bounds([part])]
    start = []
    for k in (0, 2):
        edge = Counter(round(end[k] % b.STUD, 2) % b.STUD for end in ends).most_common(1)[0][0]  # Where most studs begin
        start.append(edge + b.STUD * math.floor((low[k] - edge) / b.STUD + 1e-6))
    return b.model(file, at=(-start[0], -high[1], -start[1]), name=name)


def misplaced(file, parts, submodel=None):
    """The parts that are not placed correctly, in magenta, from the final review of this very file."""
    review = Path(file).parent / "final-review/review.json"
    report = json.loads(review.read_text(encoding="utf-8")) if review.is_file() else {}
    if report.get("model_sha256") != hashlib.sha256(Path(file).read_bytes()).hexdigest():
        return []
    marks = (report.get("buildability") or {}).get("marks", {})
    return [replace(parts[i], color=0x2FF00FF) for i in marks.get((submodel or "").casefold(), [])]


def mark(view, parts, cut=None):
    """Draw these parts again, over everything that hides them. After a section at `cut`: only those that it leaves."""
    if cut is not None:
        axis = view.axes[2]
        away = view.matrix[2][axis]  # 1 or -1: which way the viewer looks along it
        parts = [part for part in parts if max(away * end[axis] for end in b.bounds([part])) > away * cut]
    if parts:
        pens = view.thick, view.thin
        view.thick, view.thin = 93, 94  # Black outlines would hide the colour of small parts
        view.plot.pen(93, color=MAGENTA, width=0.35)
        view.plot.pen(94, color="black", width=0.08)
        view.draw(parts, fill=True)
        view.thick, view.thin = pens
        view.plot.pen(d.THIN)  # For the text that follows


def legend(plot, parts):
    """What the marker means, in the bottom left corner of a sheet that has some."""
    if parts:
        plot.comment("Legend", id="legend")
        plot.fill_style("solid")
        plot.pen(92, color=MAGENTA, width=0.1)
        plot.rect((25, 13), (6, 6), fill=True, outline=False)
        plot.pen(d.THIN)
        plot.rect((25, 13), (6, 6))
        plot.text((33, 19), "MISPLACED PART", size=2.5, anchor="top-left")
        plot.text((33, 13), "SHOWN THROUGH THE PARTS IN FRONT OF IT", size=1.8, anchor="bottom-left")


def facts(parts):
    """The size of the model, how much of it can be built and the time it took, for a title block."""
    low, high = b.bounds(parts)
    wide, tall, deep = (end - start for start, end in zip(low, high))
    return {"PARTS": len(parts), "STUDS": f"{wide / b.STUD:.4g} WIDE, {deep / b.STUD:.4g} DEEP",
            "HEIGHT": f"{tall / b.PLATE:.0f} PLATES, {tall / b.BRICK:.1f} BRICKS",
            "WIDTH X DEPTH X HEIGHT": " X ".join(f"{CENTIMETRES * size:.1f}" for size in (wide, deep, tall)) + " CM",
            "PARTS NOT PLACED CORRECTLY": MISPLACED, "CAN BE BUILT AS DESIGNED": BUILDABLE,
            "WORK TIME, HH:MM": WORK_TIME, "PART DATA": "LDRAW, CC BY 4.0"}


def title_block(plot, sheet, name, parts, title, credit, **fields):
    """The title block of a sheet, with fields of its own after its name."""
    plot.comment("Title block", id="title-block")
    d.title_block(plot, sheet.frame, title, {"SHEET": name, **fields, **facts(parts)}, subtitle=credit)
