from ldraw_tools.validation import validate_text
from conftest import mpd, ref


def codes(text, parts, **kwargs):
    return {d["code"] for d in validate_text(text, parts, **kwargs)[1]}


SOUND = mpd(ref())
IN_AN_ASSEMBLY = [
    (mpd("6 0"), "parse.invalid_line"),
    (mpd("1 4 0 0"), "syntax.field_count"),
    (mpd(ref(colour=24)), "colour.edge_on_surface"),
    (mpd(ref(colour=999999)), "model.unknown_colour"),
    (mpd(ref(colour=16)), "colour.unresolved_current"),
    (mpd(ref(position="nan 0 0")), "number.nonfinite"),
    (mpd(ref(matrix="0 0 0 0 1 0 0 0 1")), "matrix.singular"),
    (mpd(ref(matrix="1 0.2 0 0 1 0 0 0 1")), "assembly.nonrigid"),
    (mpd(ref(matrix="-1 0 0 0 1 0 0 0 1")), "assembly.nonrigid"),
    (mpd(ref("missing.dat")), "model.unknown_part"),
    (mpd(ref()+"\n"+ref(colour=1)), "assembly.duplicate"),
    (mpd(ref("child.ldr")+"\n"+ref("child.ldr", colour=1))+mpd(ref(colour=16), "child.ldr"), "assembly.duplicate"),
    (mpd("0 STEP extra\n"+ref()), "meta.step_arguments"),
    (mpd("0 BFC INVERTNEXT\n0 // comment\n"+ref()), "bfc.invertnext"),
    (mpd(ref()+"\n0 BFC CERTIFY CCW"), "bfc.certification_order"),
    (mpd("0 BFC CERTIFY INVERTNEXT\n"+ref()), "bfc.syntax"),
    (mpd("0 !TEXMAP START PLANAR 0 0 0 1 0 0 0 1 0 x.png\n"+ref()), "coverage.unsupported_meta"),
    (mpd("0 !COLOUR Foo CODE 999 VALUE #FF0000 EDGE #000000\n"+ref()), "coverage.unsupported_meta"),
    ("\ufeff"+SOUND, "encoding.bom"),
    (SOUND.replace("\r\n", "\n"), "encoding.line_endings"),
    (ref()+"\n"+SOUND, "mpd.preamble_geometry"),
    (SOUND+mpd(ref(), "MAIN.LDR"), "mpd.duplicate_section"),
    (mpd(ref("child.ldr"))+mpd(ref("main.ldr"), "child.ldr"), "mpd.cycle"),
    (mpd(ref("child  model.ldr"))+mpd(ref(colour=16), "child  model.ldr"), "coverage.filename_whitespace"),
]
IN_A_PART = [
    ("2 24 0 0 0 0 0 0", "geometry.zero_length"),
    ("3 4 0 0 0 1 0 0 2 0 0", "geometry.degenerate"),
    ("4 4 0 0 0 1 0 0 1 1 0 0 1 1", "geometry.nonplanar"),
    ("4 4 0 0 0 1 1 0 0 1 0 1 0 0", "geometry.quad_winding"),
    ("4 4 0 0 0 2 0 0 0.5 0.5 0 0 2 0", "geometry.quad_winding"),
]


def test_each_defect_is_reported_with_its_code(parts, subtests):
    for text, code in IN_AN_ASSEMBLY:
        with subtests.test(code):
            assert code in codes(text, parts)
    for body, code in IN_A_PART:
        with subtests.test(code):
            assert code in codes(mpd(body), parts, assembly=False)


def test_sound_files_pass(parts):
    assert not codes(SOUND, parts)
    assert not codes(SOUND+"Email signature\r\n19 bad\r\n", parts)  # text after 0 NOFILE
    assert not codes(mpd(ref(matrix="0.707107 0 0.707107 0 1 0 -0.707107 0 0.707107")), parts)
    assert not codes(mpd("3 0x2FF00AB 0 0 0 20 0 0 0 0 20"), parts, assembly=False)
    assert "bfc.invertnext" not in codes(mpd("0 BFC CERTIFY CCW\n0 BFC INVERTNEXT\n\n"+ref()), parts, assembly=False)


def test_an_old_part_is_replaced_by_a_part_never_by_its_first_subfile(official):
    """61409 is obsolete: the library names no successor, only the primitives it is drawn from."""
    found = {d["message"].split()[0]: d.get("replacement") for body in ("3023.dat", "61409.dat")
             for d in validate_text(mpd(ref(body)), official)[1] if d["code"] == "part.alias_or_internal"}
    assert list(found.values()) == ["3023b.dat", None]


def test_references_case_spaces_and_transform_composition(parts):
    text = mpd(ref("Child Model.LDR", position="10 0 0", matrix="0 0 1 0 1 0 -1 0 0"))
    text += mpd(ref(colour=16, position="20 0 0"), "child model.ldr")
    model, problems = validate_text(text, parts)
    assert not problems
    occ = list(model.iter_occurrences())[0]
    assert (occ.position.x, occ.position.y, occ.position.z) == (10, 0, -20)
    assert occ.colour.code == 4
    assert model.bill_of_materials(parts=parts)[0].quantity == 1
