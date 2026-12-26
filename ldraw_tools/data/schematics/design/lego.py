"""A draft of the design in real parts. Replace this radio with your subject, and keep the script about this short.

Positions are LDU as in the plan (x to the right, y down, z to the back; the front faces -Z), so the ground is
y = 0. Collisions and floating parts may stay: the build solves them. Redraw: ./ldraw-agent schematics PATH/design
"""
from x2cad import Plot, bricks as b, drafting as d

TITLE = "Table radio"
CREDIT = "Design by AGENT AND MODEL, VERSION"
BRICK, PLATE = b.BRICK, b.PLATE

base = [b.part("3035", (0, -PLATE, 0), "black")]  # 4 x 8 plate
body = []
for course in (1, 2):
    y = -PLATE - course * BRICK
    body += [b.part("30414", (x, y, -30), "reddish brown") for x in (-40, 40)]  # Bricks with studs on their front
    body += [b.part("3001", (x, y, 0), "reddish brown") for x in (-40, 40)]
    body += [b.part("3010", (x, y, 30), "reddish brown") for x in (-40, 40)]
top = -PLATE - 2 * BRICK
roof = [b.part("87079", (x, top - PLATE, z), "reddish brown") for x in (-40, 40) for z in (-20, 20)]

# Sideways (SNOT): `up="front"` turns the studs to the front, so a plate reaches from its z to 8 LDU behind it.
speaker = [b.part("87079", (-40, -32, -48), "tan", up="front")]
dial = [b.part("3020", (40, -32, -48), "black", up="front"), b.part("14769", (40, -32, -56), "pearl gold", up="front")]

build = base + body + roof + speaker + dial  # The finished model is compared with `build`: keep the name

plot = Plot(420, 297)
d.pens(plot, 0.35)
sheet = d.sheet(plot)
views = {"FRONT": ("front", d.Frame(45, 170, 160, 80)), "FROM THE LEFT": ("left", d.Frame(235, 170, 160, 80)),
         "TOP": ("top", d.Frame(45, 65, 160, 80)), "AT AN ANGLE": ("iso", d.Frame(235, 65, 160, 80))}
scale = min(b.fit(plot, area, build, look).scale for look, area in views.values())
for name, (look, area) in views.items():
    plot.comment(name, id=look)
    view = b.fit(plot, area, build, look, scale=scale)
    if look != "iso":
        view.stud_grid(build, units="bricks" if look != "top" else "ldu")
    view.draw(build, fill=True)
    view.title((area.x, area.y + area.height + 6), name)

plot.comment("Title block", id="title-block")
low, high = b.bounds(build)
across, up, deep = (end - start for start, end in zip(low, high))
size = f"{across / b.STUD:.4g} WIDE, {deep / b.STUD:.4g} DEEP"
d.title_block(plot, sheet.frame, TITLE, {"SHEET": "DESIGN DRAFT", "PARTS": len(build), "STUDS": size,
              "BRICKS HIGH": f"{up / BRICK:.4g}", "PART DATA": "LDRAW, CC BY 4.0"}, subtitle=CREDIT)
