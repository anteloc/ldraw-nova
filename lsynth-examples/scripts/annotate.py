from pathlib import Path
import hashlib,json
BASE=Path('output/lsynth-semantic-study');ROOT=Path('lsynth-examples')
notes={}
def add(key,title,scene,construction,lesson,reuse,blocks):
 notes[key]=dict(title=title,scene=scene,construction=construction,lesson=lesson,reuse=reuse,blocks=blocks)

add('BRICK_ARC',
 'A four-fingered mechanical claw curls out from a stepped cylindrical wrist.',
 'Blue, yellow, brown and orange segmented fingers bend away from a round palm, then hook inward at their tips; a narrow conical wrist extends behind them.',
 'Round bricks, a cone, two pin-holed Technic cylinders and a central axle form the rigid wrist and palm. The four coloured branches are separate brick-arc demonstrations.',
 'Build a recognizable robotic silhouette around a distinct wrist, palm and repeated fingers; cylindrical parts can make convincing industrial housings.',
 'Treat the curved fingers as shape studies. Rotating successive bricks along a curve does not establish legal joints, articulation or a working gripper.',
 {1:'The blue curled finger provides one side of the claw; inspect its changing brick angles before copying it.',2:'The yellow finger rises on another side of the palm and curls across the opening.',3:'The brown finger adds a third hooked branch around the same wrist.',4:'The orange outer finger reaches farther around the opening, giving the claw an uneven, grasping outline.'})
add('ELECTRIC_CABLE',
 'A tall workshop lamp has a dish-shaped shade on a side arm and a cable spiralling down its mast.',
 'A small layered foot supports a slender lattice mast. The lamp hangs to one side near the top, while a blue lead follows the mast down toward its base.',
 'A train signal stand and mast supply the upright. An axle, bushes and a pin/bush connector carry the dish and electric lightbrick; the electric plug is a separate end fitting.',
 'Reuse dedicated mast, lamp and connector parts to make a slim service fixture with a clear base, support arm, shade and power route.',
 'Recheck the side-arm support and plug seating in a new model; the transparent display palette is not a statement of available colours.',
 {1:'The lead coils around the upright and approaches the lightbrick from below; the visible end fittings matter as much as the curve.'})
add('ELECTRIC_NXT_CABLE',
 'A robotics controller sits among three sensors and two motors, linked by loose cables and small coils.',
 'The central NXT brick faces a scattered bench-top arrangement of touch, light and sound sensors. Two large motors sit apart from it, with long leads looping into the gaps.',
 'The rigid modules provide their own port faces and mounting holes. Ten x933c01 cable-end references sit between those modules and the flexible paths.',
 'Lay out a controller, useful outputs and accessible sensor faces first; then route leads from actual ports without blocking mounting holes or the user controls.',
 'The local library lacks x933c01.dat, so the preview omits those plugs. This is a component-and-routing study, not a mounted robot or a verified pinout.',
 {1:'The short blue route reaches the nearby touch sensor.',2:'The brown route bends down toward the light sensor in front of the controller.',3:'The yellow lead includes a compact coil on its way to the sound sensor.',4:'The orange motor lead makes a broad loose loop beside the controller.',5:'The white motor lead includes a helical section behind the controller.'})
add('ELECTRIC_POWER_FUNCTION_CABLE',
 'A battery box and two receivers feed a bench-top cluster of four Power Functions motors.',
 'The tall battery box stands behind two smaller receiver units. Large rounded motors and slimmer rectangular motors spread outward, joined by straight leads, slack loops and coils.',
 '58119 is the battery box, 58123 the receiver, 58121 the XL motor and 58120 the medium motor. Separate 58124c01 plugs make the cable interfaces visible.',
 'Give an industrial model a readable power layout: battery access, receiver access, purposeful motor placement and restrained cable routing around the frame.',
 'The scattered modules still need mounts, output couplings and a chassis. Cable display colours do not identify voltage, polarity or electrical channels.',
 {1:'The green lead connects the battery-side area to one receiver.',2:'The tan lead supplies the other receiver area beside it.',3:'A brown route runs from the receiver cluster toward a large motor.',4:'A yellow route adds a tight coil before reaching a compact motor.',5:'An orange lead leaves a broad loop near the other large motor.',6:'A white lead uses a helical slack section on its way to the other compact motor.'})
add('ELECTRIC_POWER_FUNCTION_CABLE_HALF',
 'A lighting lead reaches a small junction box and splits into two thinner branches ending in lamp heads.',
 'The broad blue cable makes a shallow wave between a plug and a rectangular middle box. Yellow and brown branches leave the box separately, ending in differently oriented lights.',
 'The rigid pieces are a 58124c02 connector, a 62501c01 light middle box, and horizontal- and vertical-cable light-head variants 62498c02 and 62498c01.',
 'Use real junction and lamp parts to make work lights, inspection lights or a machine headlight pair; leave space for both cable exits.',
 'This is a lamp assembly laid out for inspection. Design clips or sockets for the light heads and a secure mount for the middle box in the final model.',
 {1:'The full-width blue cable enters the middle box from the separate connector.',2:'A thinner yellow branch bows toward the light with a horizontal cable entry.',3:'A thinner brown branch approaches the light with a vertical cable entry.'})
add('ELECTRIC_RCX_CABLE',
 'An RCX robotics brick is surrounded by two touch sensors, a light sensor and two small motors.',
 'Black studded plugs sit on the yellow-and-grey controller and its outlying devices. Blue and brown leads curve directly outward; yellow, orange and white leads add conspicuous slack and coils.',
 'The source combines an 884 RCX assembly, 879 touch sensors, a 2982c01 light sensor, 71427c01 motors and 5306 wire-end bricks.',
 'Treat the controller, sensor faces, motor shafts and electrical plugs as distinct interfaces; they suggest serviceable test benches and small automated machines.',
 'Several references are obsolete aliases, and the controller inherits colour 16. Resolve actual library replacements and mounting geometry before building a new circuit or chassis.',
 {1:'The blue lead runs to the touch sensor beside the controller.',2:'The yellow lead includes a long coil before reaching the second touch sensor.',3:'The brown lead bends around toward the low light-sensor brick.',4:'The orange motor lead lies in a broad loose coil.',5:'The white motor lead has a tighter spring-like coil; this is cable slack, not a suspension spring.'})
add('FIBER_OPTICS_CABLE',
 'A four-cylinder V engine is displayed beside an optical distributor, with coloured light guides arcing over its cylinder banks.',
 'One group shows a small box with coloured leads fanning from its face. Beside it, a compact engine has two sloping banks and repeated guide ends above them; loose guide samples lie alongside.',
 'The rigid engine uses 2850 cylinder heads, 2851 pistons, 2852 connecting rods and 2853/2854 crank pieces. Cross blocks on retained axles organize the upper row of light-guide ends.',
 'Combine a legible piston-and-crank core with ordered accessory rails. Repeated fittings and evenly separated routes can make a small engine bay look deliberate and rich.',
 'These are optical guides, not evidence of an ignition or fluid circuit. The constraints inline one 6637 distributor as 14 component placements; the supplied synthesis uses the whole part. Preserve the nested credits and recheck the legacy transforms before reuse.',
 {1:'The black electrical lead supplies the separate optical-distributor display.',2:'The first group of eight coloured guides fans outward from the distributor to demonstrate its outlet directions.',10:'Two additional loose guide samples show their small collars and end direction beside the main displays.',12:'The second black electrical lead belongs to the engine-side optical unit.',13:'The engine-side group of eight guides forms repeated arches over the two banks; inspect the rigid cross-block rail that holds their ends.'})
add('FIBER_OPTICS_CABLE_WIDE',
 'Two broad light guides sweep around a compact, symmetrical frame of axle joiners, cross blocks and hanging levers.',
 'Blue and yellow loops bend outward from two upper fittings, then turn inward near the lower levers. A horizontal perforated beam spans the small rigid frame behind them.',
 'The mirrored fittings combine 6538a joiners, 32062 short axles, 32184 and 32291 cross blocks, 6536 connectors, 2853 crank pieces and a 40490 beam.',
 'Study the small rigid offset assemblies and their paired layout as ideas for an instrument bracket, cable guide or compact service head.',
 '4173497.dat is unresolved in the local library, so the larger parent unit is absent from the preview. The visible linkage does not establish the complete device or its operation.',
 {1:'The blue loop wraps around one side of the frame and returns to a low fitting.',2:'The yellow loop mirrors the broad route on the other side; the paired rigid brackets are the reusable construction detail.'})
add('HOSE_FLEXIBLE_12L',
 'A small three-wheeled exploration rover has a bubble cockpit, chunky wheels and corrugated hoses along its sides.',
 'The rounded canopy dominates a low, angular chassis. Three exposed wheels spread around it, while blue and yellow ribbed hoses climb from the front edges toward equipment behind the cockpit.',
 '30324 wheels connect to a System-and-Technic chassis with liftarms, axle pins and towball pins. Slopes, clips, grilles, an antenna and the 30083 hinged dome supply the vehicle detail.',
 'Make an industrial rover recognizable through wheel stance, cockpit volume and an equipment cluster; route hoses around that composition instead of filling every surface with detail.',
 '3020a.dat is missing locally. Inspect all wheel mounts, canopy clearance and hose-end fittings in a complete dependency-resolved model before adapting the chassis.',
 {1:'The blue corrugated run frames one cockpit edge and connects front and rear equipment areas.',2:'The yellow run balances the other side of the canopy; the two hoses act as strong silhouette lines.'})
add('HOSE_FLEXIBLE_19L',
 'A science-fiction platform pairs a curved ribbed barrier with a raised turret carrying a dish and short barrel.',
 'Angular wall pieces form a low enclosure on one side. A thick column supports a broad equipment head on the other, while a dark segmented strip bows around the front; straight hose samples lie apart from the platform.',
 'System slopes and corner plates shape the platform. Large 6259 cylinders, a turntable, side-stud bricks, a dish, clips and small cylindrical fittings build the elevated head.',
 'Use a few large industrial shapes - plinth, column, equipment head and perimeter rail - then add smaller fittings at visible interfaces.',
 'The bowed strip is a hose-shape demonstration, not a certified railing. The supplied synthesis references missing 57539a/b geometry, so its hose-detail preview is incomplete.',
 {1:'The dark curved run follows the low enclosure, reading as a perimeter barrier in the scene.',2:'The straight blue run is a comparison sample beside the loose stock hose, not a second machine assembly.'})
add('HOSE_FLEXIBLE_8.5L',
 'A low mounting board carries corrugated pipes in arches, straight spans and an upright loop.',
 'Blue and yellow tubes rise in short humps from a small plate-built rack. Brown and orange samples extend farther outward, including an upright stem with a loop beside it.',
 'Wing plates, ordinary bricks and 4070 headlight bricks create the mounting positions. The loose hose and end-piece samples compare fittings with tabs and without tabs.',
 'Choose the end fitting and its direction before shaping a pipe. Small side-facing bricks can turn a flat base into a convincing pipe or cable test fixture.',
 'The upright loops are posed shape examples, not evidence that the hose supports itself or that every illustrated fitting is interchangeable.',
 {1:'The blue hose bends upward between separated side-facing mounting points.',2:'The yellow example demonstrates the tabbed-end variant in a similar bowed route.',3:'The brown route provides a longer, lower curve across the rack.',4:'The orange route curls beside an upright end, emphasizing how endpoint direction changes the silhouette.'})
add('MINIFIG_CHAIN_16L',
 'A square display board carries colourful chains stretched between studs, draped in curves and raised into loops.',
 'Short end fittings dot the baseplate. Long chains outline its edges, while other runs cross the centre, hang between raised ends or stand in tall display poses.',
 'A 16 x 16 baseplate provides the layout and 208 chain-end pieces mark the attachment points. Each coloured run is a pose of a complete minifigure chain.',
 'Small chains can make readable barriers, restrained cargo, hanging details and miniature industrial hardware when their two anchors are clearly shown.',
 'Vertical and floating poses are demonstrations, not gravity or load tests. Do not substitute these chains for Technic drive links or assume the path preserves manufactured length.',
 {1:'The first blue run establishes a long perimeter connection between two end fittings.',2:'The yellow run explores a curved path between nearby board positions.',3:'The following runs compare sweeps, raised ends and vertical poses; read the paired end fittings before copying a chain.',11:'The final run completes the pose sampler; choose a supported hanging or resting shape for a new model.'})
add('RUBBER_BAND',
 'Six small pulley arrangements show rubber bands running straight, crossing, turning around idlers and wrapping a single wheel.',
 'Several triangular loops use one large wheel and smaller guides. A blue loop crosses itself, a brown loop reaches a tiny motor pulley, and a dark ring hugs one isolated wheel.',
 'Wedge-belt wheels, bushes and small guides define the routes. One assembly pairs the 2986c01 micromotor with its 2983 pulley and a larger 3736 pulley wheel.',
 'Study shaft spacing, pulley planes and the distinction between a driven wheel and a guide; a visible belt route can explain a machine at a glance.',
 'These rigs lack complete bearing frames. The motor-side legacy case warns about an unsolvable tangent in the current synthesizer; do not copy every displayed loop as a valid belt drive.',
 {1:'The tan triangular route wraps a large wheel and two small guides, with crossings specified in the source.',2:'The orange arrangement uses another combination of small guides beside a large pulley.',3:'The yellow loop is an uncomplicated triangular outline around two small guides and a large wheel.',4:'The blue three-wheel arrangement crosses its two long runs.',5:'The brown route illustrates a micromotor-sized pulley beside a larger wheel; this legacy arrangement needs correction before reuse.',6:'The black ring wraps one wheel and is a cross-section/fit illustration rather than a transmission.'})
add('RUBBER_BELT',
 'A row of flat-belt displays compares two-wheel, triangular and multi-wheel loops around small rims.',
 'Narrow blue and brown belts run between pairs of wheels. Yellow and orange belts take longer routes around intermediate wheels; an isolated dark ring sits around a single rim.',
 'Most routes use 3482 axle-hole rims, with a 30155 rim in the final sample. There is no shared chassis or complete shaft-retention structure.',
 'Plan wheel centres and supporting shafts as one layout before adding a belt. Different silhouettes can suggest a conveyor, compact drive or guide roller assembly.',
 'The fourth legacy route produces a tangent warning in the current synthesizer. A rim that looks suitable is not automatically a mechanically compatible pulley.',
 {1:'The blue belt forms a simple narrow loop around two aligned rims.',2:'The yellow belt takes a triangular route with an intermediate change of direction.',3:'The brown belt compares another two-rim span.',4:'The orange multi-wheel route explores a more complex return path; retain it as a layout study until its tangent problem is resolved.',5:'The black single-rim loop is a fit sample, not a complete drive.'})
add('STRING_HOSE',
 'Small winch and pulley displays show cord wound around shafts, lowered to hooks and looped over wheels.',
 'A blue cord leaves a reel and passes around a large hanging hook block. Beside it, a yellow line descends from a wound shaft to a smaller hook, and another shaft carries a short brown winding.',
 'The rigid pieces include a 32012 reel, 4185 sheaves, a large 30 hook, a 3127 plate-mounted hook and short axles. Other samples compare closed and open cord routes.',
 'A crane needs recognizable rope hardware: drum, sheave, hook block and supports. Follow the continuous line through those parts before designing the surrounding boom.',
 'The display leaves shafts and upper supports unframed; rope anchoring, a brake and mechanical advantage remain unproven. The supplied synthesis contains only the first three studies; the three later STRING_BAND routes are present only in these constraints.',
 {1:'The blue cord winds across the reel and drops around the large hook pulley; keep the drum and hook block distinct.',2:'The yellow winding descends to the small plate-mounted hook and folds back at its attachment.',3:'The brown sample shows a few turns around a bare axle with a free end.',4:'The orange route is a closed loop around two sheaves.',5:'The tan route passes around one sheave between two path markers; the markers are not real anchors.',6:'The light-blue open route uses path markers without a wheel, demonstrating a free span rather than supported machinery.'})
add('STRING_xxL',
 'A long measuring-board display compares straight, bowed and hanging strings between small end fittings.',
 'Several coloured runs lie above narrow rows of plates like samples on a ruler. Others leave the board in broad curves or climb to a raised end; short axle-mounted details sit nearby.',
 'Long plates organize the comparison. Small 572a end-stud references mark the string ends, and short axles illustrate an alternate support context.',
 'Use visible end fittings and deliberate sag to make ropes legible at model scale; separate a loose cord, a tensioned route and a decorative outline in the design brief.',
 'Length labels are synthesis presets, not measured tension or stock-length certification. This legacy source also places an internal primitive and contains rounded/nonrigid transforms.',
 {1:'The 41L blue preset is the longest straight sample along the plate board.',2:'The 31L yellow preset compares a shorter span along the same layout.',3:'The 21L brown preset shortens the comparison again.',4:'The orange preset introduces grip-style ends.',5:'Two 11L presets compare short routes near the board.',7:'The later samples leave the straight comparison row to show larger curves and raised endpoints.',8:'Grip-style samples demonstrate that the end hardware must be considered separately from the string route.',11:'The last 21L sample completes the curved-endpoint comparison.'})
add('TECHNIC_AXLE_FLEXIBLE',
 'An open, swept frame has angular upper rails and two smooth curved lower edges.',
 'Paired grey connector rails taper and change angle along their length. Blue and yellow flexible axles sweep below them, held near the ends and at intermediate upright supports.',
 'Bent liftarms, short rigid axles, axle joiners and angle connectors #1, #3 and #5 make the upper skeleton. The flexible axles provide continuous contours between its fittings.',
 'Use rigid connector geometry to establish a canopy, guard or body outline, then use flexible axles for the long visual curve. Matching paired rails gives a light, deliberate silhouette.',
 'This is a contour/frame study, not evidence of a flexible torque-transmission shaft. Check connector orientation, insertion depth and frame rigidity before reusing it.',
 {1:'The blue flexible axle follows one lower edge and changes depth at the intermediate support.',2:'The yellow 19L preset mirrors the contour on the other side; the paired rigid skeleton determines the overall shape.'})
add('TECHNIC_CHAIN_LINK',
 'Five chain-drive displays compare small gear pairs, a long supported route, a turntable loop and a single gear wrap.',
 'Two compact coloured loops sit above a long blue chain run. A pale chain curves around a low turntable assembly, while a separate brown loop hugs one gear.',
 'The principal wheels are 4019 16-tooth, 3648a 24-tooth and 3647 8-tooth gears. Technic bricks and axle pins support the long arrangement; the turntable uses 2855 and 2856.',
 'Show a clear drive route and retain each gear on a supported shaft. Intermediate wheels can reshape the chain envelope without turning the scene into a clutter of unrelated gears.',
 'The fourth legacy route gives a tangent warning in the current synthesizer. Tooth engagement, link closure, shaft support and tension still need checking after selecting a smaller study.',
 {1:'A yellow capsule-shaped loop joins two 16-tooth gears.',2:'An orange loop compares a second pair at another spacing and angle.',3:'The blue supported route passes around large end gears and two smaller intermediate gears; the brick rail supplies the mounting context.',4:'The pale chain follows a turntable and a separate gear in a different plane; inspect this problematic legacy route before reuse.',5:'The brown single-gear loop is a wrap sample rather than a complete transmission.'})
add('TECHNIC_CHAIN_LINK_WITH_TWO_STUDS',
 'Three loops of studded chain wrap around coarse-toothed wheels of very different sizes.',
 'Black links form a small low loop, a taller angled loop and a broad loop dominated by one large wheel. The studs on the outward faces suggest attachment points for carried pieces.',
 'This is the older large-tooth gear family: 569, 570, 641, 642, 644 and 741. Their wheel geometry is distinct from the modern small Technic gear examples.',
 'Studded links offer a visual starting point for moving trays, buckets or conveyor flights; design those attachments around the actual link and wheel family.',
 'The wheels have no complete bearing frame here. Studs do not make the links interchangeable with another chain or track system; add support, retention and clearance studies.',
 {1:'The first loop compares a small and a very large coarse-toothed wheel.',2:'The second loop makes a taller arrangement around another gear pairing.',3:'The final loop explores a more compact route using the smaller coarse-toothed wheels.'})
add('TECHNIC_CHAIN_TREAD',
 'Two short track units carry broad hinged pads around small and large gear wheels.',
 'One track has a larger, taller oval envelope than the other. Transparent brick rails sit inside the loops, leaving the wheel centres and the underside of the pads visible.',
 '3702 and 3700 Technic bricks, plates and 3749 axle pins provide small carrier frames. The two examples compare 3648b 24-tooth and 3649 40-tooth wheels.',
 'Build a track module from its carrier rail and wheel centres outward. Track width, end-wheel size and visible pad spacing strongly determine the vehicle silhouette.',
 'These are separate size comparisons, not a finished matched pair of vehicle tracks. Colour 16 is unresolved in one block; drive, axle retention and full chassis attachment need review.',
 {1:'The first loop uses the smaller end wheels on its brick carrier.',2:'The second loop uses larger wheels and therefore makes a taller track envelope.'})
add('TECHNIC_CHAIN_TREAD_38',
 'A long track carrier has four large wheels between small end wheels, with a spring-and-link detail at one end.',
 'Wide yellow tread pads form a low, elongated loop. A row of large wheels fills the middle, while smaller wheels lift the track slightly at each end; long beams run behind them.',
 'Three 32525 beams organize the carrier. 57519 and 57520 sprockets, half bushes, belt wheels and angle connectors build the wheel stack; 731/732 shock parts form the spring detail.',
 'Study the wheel plane, bush spacing, carrier rails and end-wheel mounting as one assembly. A clear repeated roller rhythm gives tracked industrial machinery a convincing silhouette.',
 'The four middle sprocket placements are repeated on the return route: eight records describe four coincident wheel positions. Count each real wheel once in a new assembly; verify the spring linkage before calling it a tensioner.',
 {1:'The route visits both sides of the carrier. Repeated middle-wheel constraints describe the outgoing and return paths, not extra physical wheels.'})
add('TECHNIC_FLEX-SYSTEM',
 'A tall open linkage frame carries crossed thin cables, a curved outer guide and a small clipped rail display at its foot.',
 'Two long side members lean slightly between top and bottom rails. Blue and yellow diagonals cross the opening; a brown sleeve bows along one side with an orange cable emerging near its ends.',
 'Technic brick rails, 2900 Flex-System connectors, axle pins, bushes and 2825 levers form the main rig. Clips and mechanical arms demonstrate separate ways to hold thin tubes below it.',
 'Distinguish a cable end, a guide-sleeve mount and a lever pivot. Purposeful brackets and visible termination points make a remote-control linkage more convincing than a loose curve.',
 'The crossing cables do not certify structural bracing, and the outer sleeve does not prove a working push-pull linkage. Check pivots, end retention, relative travel and fixed sleeve mounts.',
 {1:'The blue diagonal spans between pin-hole end connectors on opposite sides of the frame.',2:'The yellow diagonal crosses the blue one at a slightly different depth.',3:'The brown outer sleeve runs between two rigid guide mounts beside the frame.',4:'The orange inner cable continues beyond the sleeve toward the small levers; distinguish the moving cable from its fixed guides.',5:'The grey lower tube demonstrates clip-mounted support near the foot of the frame.',6:'The purple tube passes through a row of mechanical-arm clips, illustrating repeated hangers.',7:'The green straight tube is another clipped support sample in front of the frame.'})
add('TECHNIC_PNEUMATIC_HOSE',
 'A hand pump, a two-port pneumatic cylinder and a lever valve are connected by three looping hoses.',
 'Two tall cylinders stand beside a low valve on a small perforated-brick support. Blue, yellow and brown hoses make the connections visible; straight tube samples and a loose ring sit separately in front.',
 '2797c01 is the hand pump, 2793c01 the two-port cylinder and 4694c01 the valve. Technic bricks and friction pins provide part of the mounting context.',
 'Build a pneumatic machine around accessible controls, the cylinder mounting points and the actual nozzles. Deliberate hose routes can make the air system readable without hiding the mechanism.',
 'The arrangement demonstrates components and routing, not a supported working machine. Preserve pump/valve access, verify each nozzle and cylinder stroke, and separate the loose tube samples from the functional assembly.',
 {1:'The blue route links the pump-side nozzle to the valve area and includes a visible slack loop.',2:'The yellow route runs from the valve area to the upper cylinder port.',3:'The brown route reaches the other cylinder port by a lower route.',4:'The orange straight sample demonstrates a beveled-end hose form away from the assembly.',5:'The white straight sample compares the alternate hose definition.',6:'The tan closed loop is a free shape example, not an additional pneumatic circuit.'})
add('TECHNIC_RIBBED_HOSE',
 'Ribbed hoses form a tall arch, a low U-shaped return and two straight comparison lengths.',
 'Blue and yellow spans meet at the crown of the arch above two small supports. A brown hose turns back near a pin-bearing brick, while orange and purple lengths lie alongside.',
 '2460 tiles with pins and 4730 pin-bearing bricks provide distinct anchoring contexts. A separate 3673 pin appears near the arch base.',
 'Use repeated ribs as a restrained industrial texture for ducts, machine guards or service loops, with visible rigid supports at the endpoints.',
 'Two rendered spans touching at the arch crown do not establish a connector. Verify the actual end fit and support of each span before treating the arch as one buildable hose.',
 {1:'The blue span rises from one pin-supported base toward the top of the arch.',2:'The yellow span completes the other half of the displayed arch.',3:'The brown span makes a low return beside a pin-bearing brick.',4:'The orange straight length is a comparison sample.',5:'The purple straight length provides a second comparison sample.'})
add('TECHNIC_TREAD',
 'Three rubber-track layouts compare a bent lower run, a straight carrier and an angled wheel frame.',
 'Broad black, inherited-colour and blue loops sit side by side. Their interiors expose different axle arrangements: a low deflected run, three aligned wheels and a compact angled carrier.',
 'Long Technic bricks, short liftarms, angled liftarms, axles and bushes support 32007 sprocket wheels and thin 32089 variants. The bushes show where wheel position is retained along each shaft.',
 'Design wheel support and axial retention before drawing the tread. Compare the complete return path and frame clearance when changing a track module profile.',
 'These are continuous-tread layouts. The supplied synthesis hides all nine wheel constraints as MLCAD HIDE records, so use this source to inspect wheel placement. Verify full support, tread fit and the inherited colour before adapting one into a vehicle.',
 {1:'The black loop follows three wheels with the middle wheel lowered, showing a deflected run and its link supports.',2:'The second loop uses three aligned wheels on a long brick carrier.',3:'The blue loop uses thin sprockets on angled liftarms; its rigid carrier differs from the straight examples.'})
add('TECHNIC_TREAD_CRAWLER',
 'A vintage crawler display compares low, stepped and upright tracks plus two single-wheel wraps.',
 'A small blue oval sits above a wider yellow loop. A brown loop climbs between unequal wheels on a tall brick support, while orange and black rings surround isolated wheels beside them.',
 '7049 bearing bricks with integral axle bushes carry older 7039, 715 and 35 wheel assemblies. Ordinary bricks raise and offset some wheel positions.',
 'A dedicated bearing brick and matching wheel pack can define a compact undercarriage. Learn the support interface before choosing the track outline or substituting newer wheels.',
 'These old cylindrical-axle wheel assemblies are not generic modern cross-axle wheels. Single-wheel legacy routes generate tangent warnings; the display does not prove tread size, tension or a complete drivetrain.',
 {1:'The blue loop wraps two small equal wheels carried by bearing bricks.',2:'The yellow layout uses two larger end wheels and a raised small guide wheel, producing a stepped upper run.',3:'The brown track spans unequal wheels on a taller brick-built support.',4:'The orange loop wraps one small wheel as a fit sample; it is not an independent track module.',5:'The black loop wraps one larger wheel as another fit sample.'})

files=sorted(ROOT.glob('*-Constraints.*'))
assert len(notes)==len(files)==26
records=[]
for path in files:
 key=path.stem.removesuffix('-Constraints');n=notes[key]
 original=(BASE/'originals'/path.name).read_bytes();old=original.decode('utf-8').splitlines()
 newline='\r\n' if b'\r\n' in original else '\n'
 lines=['0 '+n['title']];inserted=False;block=0;added=[]
 def comment(s):
  line='0 // '+s;lines.append(line);added.append(line)
 for line in old[1:]:
  if line.startswith('0 SYNTH BEGIN '):
   block+=1
   if block in n['blocks']:comment(f"Study {block}: {n['blocks'][block]}")
  lines.append(line)
  if not inserted and line=='0 Unofficial Model':
   for label,k in [('Scene','scene'),('Rigid construction','construction'),('Build lesson','lesson'),('Reuse','reuse')]:comment(label+': '+n[k])
   inserted=True
 assert inserted and max(n['blocks'])<=block
 new=(newline.join(lines)+newline).encode('utf-8')
 path.write_bytes(new)
 records.append(dict(file=path.name,title=n['title'],before_sha256=hashlib.sha256(original).hexdigest(),after_sha256=hashlib.sha256(new).hexdigest(),added_comments=added,blocks=block))
(BASE/'annotations.json').write_text(json.dumps(notes,indent=2))
(BASE/'annotation-changes.json').write_text(json.dumps(records,indent=2))
print('Annotated',len(records),'files;',sum(len(r['added_comments']) for r in records),'semantic comments')
