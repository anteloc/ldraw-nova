# Lattice fence holds a plate sideways

![Lattice fence holds a plate sideways](image.png)

- **Need:** Fix a plate or detail sideways onto a lattice fence
- **How it works:** A stud of a plate pushes into an opening of the fence lattice from the front, so the plate stands vertically against the fence with its underside facing outward. It works on both the low and the tall 1 x 4 lattice fence.
- **Numbers:** Plate at 90 degrees to upright. Tall fence: 48 LDU high, plate stud face 3 LDU in front of the fence centre line, plate centre 20 LDU below the top. Low fence: 24 LDU high, stud face 10 LDU in front of the centre line, plate centre 10 LDU below the top. Both fences 4 studs long.
- **Key parts:** 3185 tall 1 x 4 x 2 lattice fence; 3633 low 1 x 4 x 1 lattice fence; 3023b clear 1 x 2 plate pushed sideways into the lattice
- **Mount:** The fence stands on studs by its 1 x 4 base. The sideways plate offers its underside, facing the front, to carry the detail.
- **Adapt:** Move the plate to other lattice openings or use a 1 x 1 part; choose the fence height to suit the detail.
- **Care:** The plate is held only by studs in the lattice openings; the depths differ between the two fences.

## Place it

```json
"assets": ["../../examples/techniques/0142-fence-side-stud/model.mpd"]

{"id": "fence-side-stud", "ref": "0142 - tall-fence-with-plate.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [30, -0.006, 50]}}
```

Its colours: 25 Orange, 47 Trans_Clear. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0142 - tall-fence-with-plate.ldr` | result | Tall 1 x 4 lattice fence with a 1 x 2 plate plugged into its front. | `"on": {"socket_at": [30, -0.006, 50]}`; 4 undersides fit a host |
| `0142 - low-fence-with-plate.ldr` | variant | Low 1 x 4 lattice fence with the same sideways 1 x 2 plate. | `"on": {"socket_at": [115, 0, 119]}`; 4 undersides fit a host |

Source: [brick.camp 0142](https://brick.camp/entry/fence-1x4/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0142",
 "title": "Lattice fence holds a plate sideways",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Fix a plate or detail sideways onto a lattice fence. A stud of a plate pushes into an opening of the fence lattice from the front, so the plate stands vertically against the fence with its underside facing outward. It works on both the low and the tall 1 x 4 lattice fence.",
 "aliases": ["technique:0142"],
 "families": ["technique", "directions"],
 "subjects": ["sign on a fence", "attach something sideways to a railing", "hang a plaque on a lattice", "flower box on fence", "sideways stud in trellis", "gate decoration", "90 degree mount on railing"],
 "techniques": ["stud tilt 90"],
 "key_parts": ["3023b", "3185", "3633"],
 "section": "0142 - tall-fence-with-plate.ldr",
 "model": "examples/techniques/0142-fence-side-stud/model.mpd",
 "model_sha256": "ea8682078a407337b072c1abeac5f5ca2f354cd00cf12a5dbd59b461a48ed65f",
 "parts_digest": "ba997b6f1db5d5f3",
 "preview": "examples/techniques/0142-fence-side-stud/image.png",
 "source": "https://brick.camp/entry/fence-1x4/"
}]
```
