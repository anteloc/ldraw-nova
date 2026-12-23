"""Vehicle families whose construction is not a car chassis with a different body."""
from .architecture import Module
from .vehicle_details import detail_module, vehicle_colours
from .vehicles import smooth_deck


def motorcycle(palette):
    c=vehicle_colours(palette)
    m=Module('touring-motorcycle','Vintage System motorcycle; front -Z, both tyres meet Y=0')
    # 85983c01 -> 50859bc01 -> 50862c01 establishes these fitting offsets.
    # Use proper yaw rotations for the symmetric wheels, not the shortcut's
    # legacy reflected wheel matrix. Tyre radius includes its actual tread.
    radius=26.614
    frame_h=radius-3.7
    body_h=frame_h+41.5
    m.add('50859b',c['chassis'],h=frame_h,z=-.5,id='frame-and-handlebars')
    m.add('85983',c['body'],h=body_h,z=2.5,id='vintage-fairing')
    m.step()
    for label,z in [('front',-53.5),('rear',53.5)]:
        m.add('50862',c['metal'],h=radius,z=z/20,yaw=90,id=label+'-rim')
        m.add('50861',256,h=radius,z=z/20,yaw=90,id=label+'-tyre')
    m.step()
    m.add('3839b',c['metal'],h=body_h+8,z=2.5,yaw=90,id='luggage-rack')
    m.add('3069b',c['wood'],h=body_h+16,z=2.5,yaw=90,id='rack-pad')
    m.anchor('rack',h=body_h+8,z=2.5)
    return m


def launch(palette):
    c=vehicle_colours(palette)
    m=Module('harbour-launch','Open harbour launch; hull floor datum Y=0, front -Z; no buoyancy claim')
    m.add('2551',c['body'],id='moulded-hull')
    m.add('3035',c['roof'],h=8,z=1,yaw=90,id='cockpit-deck')
    m.step()
    m.add('3823',c['glass'],h=56,z=-1.5,id='windscreen')
    m.add('4079',c['wood'],h=16,z=1,id='helmsman-seat')
    m.add('3829c01',c['chassis'],h=16,z=-.5,id='helm')
    m.add('3069bp25',c['chassis'],h=16,z=-1.5,id='instruments')
    m.add(detail_module('navigation-lights',palette),c['roof'],h=56,z=-1.5,id='navigation-lights')
    m.step()
    m.add('30340','@colours.Orange',.5,16,4.5,id='life-ring')
    m.add('6141',c['metal'],h=48,z=-7.5,id='bow-marker')
    return m


def family_model(name,palette):
    return {'touring-motorcycle':motorcycle,'harbour-launch':launch}[name](palette)
