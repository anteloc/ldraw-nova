"""System vehicles: measured running gear and editable family-specific plans.

X is width, -Z is forward, Y=0 is the road. Authoring helpers use X/Z studs
and h upwards in LDU, exactly like Module. No complete part is scaled/mirrored.
"""
from __future__ import annotations

from .architecture import Module
from .common import jsonable
from .vehicle_details import vehicle_colours


WHEEL_PACKS = {
    'classic': dict(holder='4600', rim='4624', tyre='3641', radius=18.0,
                    rim_x=30.0, tyre_x=30.0, holder_stud_y=0.0,
                    tyre_offset=0.0, source='4624c01.dat',
                    description='Small wheel-pin running gear for compact four-stud bodies.'),
    'touring': dict(holder='6157', rim='6014b', tyre='6015', radius=25.0,
                    rim_x=40.0, tyre_x=46.0, holder_stud_y=8.0,
                    tyre_offset=-6.0, source='6014bc01.dat',
                    description='Extended wheel pins, separate rims and wide tyres for six-stud bodies.'),
}

DESIGNS = {
    'touring-motorcycle': dict(title='Touring motorcycle', palette='heritage-racing', length=10,
                               profile='motorcycle', lesson='Dedicated motorcycle frame and vintage fairing, separate spoked wheels/tyres and a rear luggage rack.'),
    'harbour-launch': dict(title='Harbour launch', palette='coastal-delivery', length=14,
                           profile='watercraft', lesson='Purpose-made boat hull, open helm with a real seat and steering wheel, navigation lights and life ring.'),
}


def smooth_deck(module, width, start, depth, h, colour):
    """Broad 4/6-wide tiled surface; start/depth on the integer stud grid."""
    if width not in {4,6} or not isinstance(depth, int) or depth < 0:
        raise ValueError('Smooth deck needs width 4 or 6 and nonnegative integer depth')
    for z in range(start, start+depth-1, 2):
        module.add('87079' if width==4 else '69729', colour, h=h, z=z+1)
    if depth % 2:
        module.add('2431' if width==4 else '6636', colour, h=h, z=start+depth-.5)


def wheel_report(parts, name=None):
    if name is not None and name not in WHEEL_PACKS:
        raise ValueError('Unknown wheel pack; use vehicle wheels')
    result = {}
    for key, pack in WHEEL_PACKS.items():
        if name and key != name:
            continue
        measured = {}
        for role in ('holder', 'rim', 'tyre'):
            code = pack[role]
            geometry = parts.geometry(code)
            if not geometry.complete:
                raise ValueError(f'Incomplete wheel geometry: {code}')
            measured[role] = dict(ref=code+'.dat', description=parts.by_code[code],
                                  bounds=jsonable(geometry.bounds))
        result[key] = dict(**pack, measured=measured,
                           track_ldu=2*pack['tyre_x'],
                           holder_at=[0, -pack['radius']-5, 0],
                           deck_top_y=-pack['radius']-13+pack['holder_stud_y'],
                           note='Rim/tyre transform comes from the named official shortcut. '
                                'Holder pins run along X at local Y=5. Separate BOM leaves; '
                                'inspect connector coverage and rolling clearance after assembly.')
    return result


def axle(pack='touring', *, rim_colour=71):
    """One wheel pair at Z=0, tyres on Y=0; deck anchor is a stud body plane."""
    if pack not in WHEEL_PACKS:
        raise ValueError('Unknown wheel pack')
    p = WHEEL_PACKS[pack]
    m = Module(f'axle-{pack}', 'Fixed wheel-pin axle; separate rims and tyres; ground Y=0')
    m.add(p['holder'], 0, h=p['radius']+5, id='holder')
    for side, sign in [('left', -1), ('right', 1)]:
        # Both outside faces point outwards using rotations, never reflections.
        m.add(p['rim'], rim_colour, sign*p['rim_x']/20, p['radius'],
              yaw=-90*sign, id=side+'-rim')
        m.add(p['tyre'], 256, sign*p['tyre_x']/20, p['radius'],
              yaw=-90*sign, id=side+'-tyre')
    m.anchor('deck', h=p['radius']+5-p['holder_stud_y'])
    return m


def vehicle_plan(name, palette=None):
    if name not in DESIGNS:
        raise ValueError('Unknown vehicle; use vehicle list')
    palette = palette or DESIGNS[name]['palette']
    vehicle_colours(palette)
    from .vehicle_families import family_model
    plan = family_model(name, palette).plan()
    plan['author'] = 'ldraw-nova vehicle examples'
    return plan


def design_brief(name, palette=None):
    if name not in DESIGNS:
        raise ValueError('Unknown vehicle; use vehicle list')
    d = DESIGNS[name]
    profile=d['profile']
    vehicle_colours(palette or d['palette'])
    result=dict(subject=d['title'], construction='System and dedicated vehicle parts; no Technic mechanisms',
                profile=profile, axes='X width, -Z forward, negative Y up; see model-specific datum in the guide',
                body_length_studs=d['length'],
                palette=palette or d['palette'], silhouette=d['lesson'],
                focal_feature='Front light/grille identity and overall silhouette',
                supporting_features=['Matched wheel arches and stance', 'Contrasting glazing and roof'],
                quiet_surfaces=['Bonnet', 'Roof', 'Cargo sides or bed'],
                review_views=['home','front','back','left','right','top','bottom'],
                limitations=['Teaching starting point: adapt shapes and interfaces to the requested subject.',
                             'Driver fit, dynamics, rolling friction and retail part/colour availability require separate review.'])
    if profile=='motorcycle':
        result.update(ground_y=0, focal_feature='Vintage fairing and exposed spoked wheels',
                      supporting_features=['Moulded frame, saddle and handlebars', 'Rear luggage rack'],
                      quiet_surfaces=['Front fender', 'Fairing'],
                      dedicated_parts=['50859b','85983','50862','50861'])
    else:
        result.update(datum='Hull interior floor Y=0; not a waterline', focal_feature='Low open boat hull and glazed helm',
                      supporting_features=['Seat, helm and instruments', 'Navigation lights and life ring'],
                      quiet_surfaces=['Hull sides', 'Bow'],
                      dedicated_parts=['2551','4079','3829c01','30340'])
    result['interior']='Dedicated seat and controls; figure fit and headroom untested'
    return result
