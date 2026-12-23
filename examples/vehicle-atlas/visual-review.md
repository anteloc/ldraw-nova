# Vehicle atlas visual and construction review

Reviewed 2026-09-24. Opened all six views (home, front, back, right, top and
bottom) for the complete vehicles and six fitting recipes, including six-view
contact sheets of the final images. The review now covers the touring
motorcycle and the harbour launch. Each `visual-review.json` identifies the
exact MPD hash. This is image and digital assembly review, not a physical build.

| Model | Physical placements | Visual focus |
|---|---:|---|
| Touring motorcycle | 8 | Vintage fairing, actual frame/handlebars, spoked wheels and luggage rack |
| Harbour launch | 12 | Moulded hull, glazed helm, seat, lights and a visible life ring |

## Revisions made after inspection

The motorcycle follows the actual fairing/frame and rim/tyre shortcut offsets.
Its symmetric wheel geometry uses proper rotations, avoiding the reflected
matrix in a legacy shortcut. The launch's ring sits clear of the seat back and
hull walls. Its hull floor is the datum, not an inferred waterline.

The detail previews expose real fitting geometry: the seat back projection,
steering stand, instrument slope, upright control stick, recessed side-stud mirror,
chest lattice, lamp crossbar and engine shell/core. These are compact building
lessons. Minifigure knee room, hand reach, headroom and access remain untested.

## Evidence and limits

Every example passes assembly checks; complete vehicles pass their selected
family profile. Python and LeoCAD BOMs match by reference, colour and quantity.
Sources, reports and render manifests share hashes. Motorcycle checks find
the expected tyres at the declared ground plane and no curated rectangular
body intrusions into the tested wheel space. Boat checks explicitly omit
road-wheel tests and do not infer buoyancy.

The launch has one structural group plus three round lamps. All structural parts in those models must share a group in the
regression tests. Motorcycle frame/fairing/wheel metadata does not establish its
snap connections: seven groups remain, with inspected official shortcut offsets
providing placement evidence. Fitting recipes form one group except the two
round navigation lamps, whose socket metadata is incomplete.

No physical assembly, general solid-intersection analysis, rolling/friction,
strength, balance, figure-fit or retail part/colour availability test was performed.
Curved, hollow and sideways interfaces still need that review for a physical
build. `physical_validity: not_proven` is retained throughout.
