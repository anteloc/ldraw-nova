"""The building manual shows every step once, in an order that can be followed, as vector drawings."""
from collections import Counter
import hashlib
import json

import pymupdf

from ldraw_tools import instructions
from ldraw_tools.common import get_parts, library_path

TURN = '1 0 0 0 1 0 0 0 1'
# The hut uses its wall twice, in two steps; the wall holds a frame, which it needs twice at once.
HUT = f'''0 FILE hut.ldr
0 [AI-GENERATED] Hut
0 Name: hut.ldr
0 Author: Claude
1 2 0 0 0 {TURN} 3031.dat
0 STEP
1 16 0 -24 -30 {TURN} wall.ldr
1 14 0 -24 0 {TURN} 3003.dat
0 STEP
1 16 0 -24 30 {TURN} wall.ldr
1 1 0 -48 0 {TURN} 3003.dat
0 STEP
1 16 0 -72 0 {TURN} lamp.ldr
0 FILE wall.ldr
0 Wall
1 4 0 0 0 {TURN} 3001.dat
0 STEP
1 15 -20 -24 0 {TURN} frame.ldr
1 15 20 -24 0 {TURN} frame.ldr
0 FILE frame.ldr
0 Frame
1 16 0 0 0 {TURN} 3003.dat
1 16 0 -8 0 {TURN} 3022.dat
0 FILE lamp.ldr
0 Lamp
1 46 0 0 0 {TURN} 3005.dat
'''


def rows(document):
    return [(step.title, step.place, step.level, step.copies, step.start, step.end) for step in document.steps]


def check_order():
    """A submodel is built once, right before the step that needs it."""
    manual = instructions.Manual(HUT)
    assert rows(manual) == [
        ('hut', (1, 4), 0, 1, 0, 1), ('wall', (1, 2), 1, 1, 0, 1), ('frame', (1, 1), 2, 2, 0, 2), ('wall', (2, 2), 1, 1, 1, 5),
        ('hut', (2, 4), 0, 1, 1, 7), ('hut', (3, 4), 0, 1, 7, 13), ('hut', (4, 4), 0, 1, 13, 14)]
    placed, again, lamp = (manual.steps[k].adds for k in (4, 5, 6))
    assert placed == [('wall.ldr|16', 1, None), (('3003', 14), 1, None)]
    assert again == [('wall.ldr|16', 1, (2, 4)), (('3003', 1), 1, None)]  # As in steps 2 to 4
    assert lamp == [(('3005', 46), 1, None)]  # A submodel of one part needs no steps of its own
    # The frame takes the colour of the wall around it, and all parts of the model are there.
    assert [row[1] for row in manual.parts['frame.ldr|15']] == [15, 15]
    assert Counter(row[0] for row in manual.parts[manual.root]) == {'3031': 1, '3001': 2, '3003': 6, '3022': 4, '3005': 1}


def check_pages():
    """Every step has a place of its own."""
    steps = [instructions.Step('', '', 0, 1, 0, end, adds, (1, 1))
             for end, adds in ((5, []), (9, []), (30, []), (90, []), (20, []), (300, []), (60, []), (8, []), (50, [()] * 20))]
    assert instructions.lay_out(steps, 2) == 7
    assert [step.slot[0] for step in steps] == [2, 2, 2, 3, 3, 4, 5, 5, 6]
    width, height = instructions.PAGE
    for number, step in enumerate(steps):
        page, (x, y, wide, tall) = step.slot
        assert x > 0 and y > 0 and x + wide < width and y + tall < height
        for other_page, (left, top, across, down) in (other.slot for other in steps[:number]):
            assert page != other_page or x >= left + across or y >= top + down
        for left, top, across, down in instructions.areas(step.slot[1]):
            assert x < left and y < top and left + across < x + wide and top + down < y + tall


def reviewed(folder):
    """The hut with a final review, which found a misplaced plate in the second frame of each wall."""
    model = folder / 'ai-hut.mpd'
    model.write_text(HUT)
    (model.parent / 'final-review').mkdir()
    measured = dict(parts=14, misplaced=2, misplaced_percent=14.3, buildable_percent=80, marks={'': [5, 11], 'wall.ldr': [4]})
    (model.parent / 'final-review/review.json').write_text(json.dumps(dict(
        final_review_passed=False, buildability=dict(measured, overlapping=2), model_sha256=hashlib.sha256(model.read_bytes()).hexdigest())))
    return model


def magenta(page):
    return any(drawing.get('fill') == (1, 0, 1) for drawing in page.get_drawings())


def check_pdf(folder):
    """Vector drawings, bookmarks, and misplaced parts in magenta."""
    hut, library = reviewed(folder), library_path()
    report, status = instructions.instructions(hut, library, get_parts(library))
    target = hut.with_name('ai-hut-instructions.pdf')
    assert status == 0 and report['card'] == f'| 📖 **Building manual** | [{target.name}]({target}) |'
    assert {path.name for path in hut.parent.iterdir()} == {'ai-hut.mpd', 'final-review', target.name}  # No leftovers
    with pymupdf.open(target) as manual:
        assert not any(page.get_images() for page in manual)
        assert [entry[:2] for entry in manual.get_toc()] == [[1, 'Cover'], [1, 'hut'], [2, 'wall'], [3, 'frame'], [1, 'Parts list']]
        cover, first, second, listed = (page.get_text() for page in manual)
        assert '80%' in cover and '2 of 14 (14.3%)' in cover
        assert 'x2' in first and 'as in steps 2-4' in second
        assert 'Brick 2 x 4' in ' '.join(listed.split()) and '6x' not in listed and '4x' in listed
        # The wall with the plate in it is on all pages but the parts list, and so is the legend.
        assert [magenta(page) for page in manual] == [instructions.LEGEND in page.get_text() for page in manual] == [True, True, True, False]
    hut.write_text(HUT + '0 // changed after its review\n')
    instructions.instructions(hut, library, get_parts(library))
    with pymupdf.open(target) as manual:
        assert 'not checked' in manual[0].get_text() and not any(map(magenta, manual))


def test_the_manual_shows_every_step_once_in_order_and_marks_misplaced_parts(tmp_path, subtests):
    for check, *arguments in (check_order,), (check_pages,), (check_pdf, tmp_path):
        with subtests.test(check.__doc__):
            check(*arguments)
