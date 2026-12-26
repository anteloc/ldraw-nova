"""What the sheets of a finished model share. Nothing needs a change here."""
import math
from collections import Counter

from x2cad import bricks as b, drafting as d

CENTIMETRES = 0.04  # In one LDU
WORK_TIME = "--:--"  # `ldraw-agent deliver` writes the real one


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


def facts(parts):
    """The size of the model and the time it took, for a title block."""
    low, high = b.bounds(parts)
    wide, tall, deep = (end - start for start, end in zip(low, high))
    return {"PARTS": len(parts), "STUDS": f"{wide / b.STUD:.4g} WIDE, {deep / b.STUD:.4g} DEEP",
            "HEIGHT": f"{tall / b.PLATE:.0f} PLATES, {tall / b.BRICK:.1f} BRICKS",
            "WIDTH X DEPTH X HEIGHT": " X ".join(f"{CENTIMETRES * size:.1f}" for size in (wide, deep, tall)) + " CM",
            "WORK TIME, HH:MM": WORK_TIME, "PART DATA": "LDRAW, CC BY 4.0"}


def title_block(plot, sheet, name, parts, title, credit, **fields):
    """The title block of a sheet, with fields of its own after its name."""
    plot.comment("Title block", id="title-block")
    d.title_block(plot, sheet.frame, title, {"SHEET": name, **fields, **facts(parts)}, subtitle=credit)
