"""Golden queries against the repository's knowledge base.

Each query is one an agent asks while building; an acceptable answer must
appear in the top three. Update the expectations only when a better answer
replaces a listed one, never to accommodate a worse ranking.
"""

from ldraw_tools.knowledge import brief, detail, resolve, search

GOLDEN = [
    ('side stud bracket', {'docs/agent/cards/snot.md#1-choose-a-support-with-side-studs',
                           'docs/agent/reference/snot-interfaces.md#brackets', 'b-wing-6208#front'}),
    ('plate stacking height', {'docs/agent/guides/place-parts.md#stacking-ordinary-bricks-and-plates'}),
    ('headlight brick', {'recipe-headlight-lamp'}),
    ('side stud tile cover', {'recipe-side-stud-cover'}),
    ('window in a wall', {'recipe-window-wall'}),
    ('vehicle grille bracket', {'recipe-bracket-grille'}),
    ('1x1 brick with stud on 1 side', {'docs/agent/reference/snot-interfaces.md#side-stud-bricks',
                                       'docs/agent/cards/snot.md#1-choose-a-support-with-side-studs'}),
    ('floating group gap', {'docs/agent/cards/checks.md#checks-card',
                            'docs/agent/reference/validation.md#repair-by-diagnostic'}),
    ('seat a module on side studs', {'docs/agent/cards/snot.md#3-build-surfaces-as-modules', 'recipe-side-panels'}),
    ('technic beam frame pins', {'recipe-technic-pin-frame', 'docs/agent/cards/technic.md#place-parts-by-their-ports'}),
    ('pin in a beam hole', {'docs/agent/cards/technic.md#place-parts-by-their-ports', 'recipe-technic-pin-frame'}),
    # Technic: a copyable seat-based recipe must rank in the top three. A differential has no recipe yet:
    # its spider gear rides on a post that is not a pin or axle port.
    ('rack and pinion steering', {'recipe-technic-rack-steering'}),
    ('technic chassis frame', {'recipe-technic-pin-frame'}),
    ('gear train', {'recipe-technic-gear-pair'}),
    ('wheel hub axle', {'recipe-technic-wheel-axle'}),
    ('liftarm pin joint', {'recipe-technic-pin-frame', 'recipe-technic-suspension-arm'}),
    ('pneumatic cylinder mount', {'recipe-technic-cylinder-lever'}),
    ('suspension shock absorber', {'recipe-technic-suspension-arm'}),
    ('linear actuator', {'recipe-technic-cylinder-lever'}),
    ('worm gear', {'recipe-technic-worm-drive'}),
    ('bevel gear corner', {'recipe-technic-bevel-corner'}),
    ('inverted slope under plate', {'recipe-inverted-nose', 'docs/agent/cards/snot.md#4-hang-parts-underneath'}),
    ('centre a detail half stud', {'recipe-jumper-centre'}),
    # Finished building pieces: an agent asks for the thing, not for a piece.
    ('arched window', {'piece-arched-window'}),
    ('shop window', {'piece-shop-window'}),
    ('bay window', {'piece-bay-window'}),
    ('cornice', {'piece-cornice'}),
]


def test_golden_queries_have_an_acceptable_answer_in_the_top_three(subtests):
    for query, acceptable in GOLDEN:
        with subtests.test(query):
            top = [r['id'] for r in search(query, limit=3)['results']]
            assert acceptable & set(top), (query, top)


# Building techniques, searched as the guide says: brick.camp entries that really answer the question.
TECHNIQUES = [
    ('angled wall', '0106 0112 0224'),
    ('round tower', '0057 0250'),
    ('hexagonal base', '0048 0052 0192'),
    ('star shape', '0082'),
    ('side studs inside a brick wall', '0011'),
    ('turn studs upside down', '0020 0062'),
    ('studs on both sides', '0004 0020 0077'),
    ('move a sideways face by one LDU', '0038'),
    ('sliding door track', '0195'),
    ('join two baseplates', '0206'),
    ('hold a hinge at a fixed angle', '0107'),
    ('octagon frame', '0120 0134 0239'),
    ('diamond window', '0007'),
    ('ship hull corner', '0120'),
    ('cube that accepts studs on every face', '0028'),
    ('seven sided ring', '0032'),
    ('diagonal floor tiles', '0113 0190'),
    ('rounded pillar', '0057 0126'),
    ('moorish arch', '0234'),
    ('planet', '0108 0155 0168'),
    ('clock mechanism', '0200 0210'),
    ('geodesic ball', '0155 0182'),
    ('rainbow', '0092'),
    ('wheel rim', '0051 0059 0101'),
    # Linkages, by movement and by use.
    ('swing door on a pin', 'crank-arm'),
    ('keep a platform level', 'parallelogram-linkage'),
    ('loader arm', 'parallelogram-linkage'),
    ('keep the rear axle centred', 'watt-linkage'),
    ('piston rod of a beam engine', 'watt-linkage'),
    ('nearly straight line beside the base', 'chebyshev-linkage'),
    ('walking leg', 'lambda-linkage'),
    ('turn a crank into a straight stroke', 'lambda-linkage'),
    ('exact straight line', 'peaucellier-linkage hart-a-frame hart-inversor'),
    ('press that moves exactly up and down', 'hart-a-frame'),
    ('compact exact straight line', 'hart-inversor'),
]


def test_techniques_are_found_by_the_words_of_someone_who_does_not_know_them(subtests):
    for query, acceptable in TECHNIQUES:
        with subtests.test(query):
            top = [r['id'].removeprefix('technique-') for r in search(query, family='technique', limit=3)['results']]
            assert set(acceptable.split()) & set(top), (query, top)


def test_dimensions_match_however_they_are_written():
    ids = [{r['id'] for r in search(q, limit=5)['results']} for q in ('brick 1x1 with headlight', 'brick 1 x 1 with headlight',
                                                                      'brick 1×1 with headlight')]
    assert ids[0] == ids[1] == ids[2]


def test_guide_sections_resolve_and_guidance_scope_lists_only_guides():
    row = resolve('docs/agent/cards/checks.md#checks-card')
    assert row['kind'] == 'guide-section' and 'assembly.floating_group' in row['lesson']
    whole = detail(resolve('docs/agent/cards/plan.md'))
    assert whole['open'].startswith('docs/agent/cards/plan.md') and 'orient' in whole['text']
    guides = search('stud', scope='guidance', limit=20)['results']
    assert guides and all('anchor' in r for r in guides)
    spacecraft = resolve('docs/agent/guides/design-models.md#spacecraft')['lesson']
    assert '### Establish identity and scale' in spacecraft and 'Soften blocky' not in spacecraft, 'a section prints its subsections, and nothing after them'


def test_brief_results_are_small_and_point_at_a_file():
    results = [brief(r) for r in search('side stud', limit=5)['results']]
    assert all(len(str(r)) < 600 and r.get('open') for r in results)
