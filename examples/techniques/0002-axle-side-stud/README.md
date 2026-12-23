# Side stud from a stud axle in Technic brick

![Side stud from a stud axle in Technic brick](image.png)

- **Need:** I need a side stud with an axle sticking out behind
- **How it works:** An axle 3 with stud (6587) passes through the axle hole of a 1x2 Technic brick. The stud and its flange stay on one face as a sideways stud, and the rest of the axle runs out of the other face.
- **Numbers:** Stud tilted 90 deg. Axle axis 10 LDU below the brick top, centred on the 1x2 brick, so 10 LDU off the top stud positions. Axle length 3 studs (60 LDU).
- **Key parts:** 6587 axle 3 with stud; the stud is the sideways connector; 32064a 1x2 Technic brick with axle hole centred between the studs
- **Mount:** Stack the brick normally, -Y up. The side stud faces -Z; the axle tail sticks out +Z and can carry axle-hole parts if left clear.
- **Adapt:** Another axle-hole brick works the same way. Keep room behind for the axle tail.
- **Care:** The axle's flange makes the stud sit slightly further out than a half pin's stud.

## Place it

```json
"assets": ["../../examples/techniques/0002-axle-side-stud/model.mpd"]

{"id": "axle-side-stud", "ref": "0002 - axle-stud-brick.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-70, -0.025, -30]}}
```

Its colours: 14 Yellow, 28 Dark_Tan. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0002 - axle-stud-brick.ldr` | result | 1x2 Technic brick with the stud axle pushed through it. | `"on": {"socket_at": [-70, -0.025, -30]}`; 2 undersides fit a host |
| `0002 - axle-stud-parts.ldr` | exploded view | The brick and the stud axle shown apart. | – |

Source: [brick.camp 0002](https://brick.camp/entry/axle-3-stud-in-technic-brick/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0002",
 "title": "Side stud from a stud axle in Technic brick",
 "kind": "technique",
 "scope": "construction",
 "lesson": "I need a side stud with an axle sticking out behind. An axle 3 with stud (6587) passes through the axle hole of a 1x2 Technic brick. The stud and its flange stay on one face as a sideways stud, and the rest of the axle runs out of the other face.",
 "aliases": ["technique:0002"],
 "families": ["technique", "directions"],
 "subjects": ["sideways stud", "stud on side of brick", "centred side stud", "half stud offset side connection", "SNOT with Technic axle", "side detail with rear axle", "headlight or nozzle on wall", "stud between two studs sideways"],
 "techniques": ["stud tilt 90", "stud shift 10"],
 "key_parts": ["32064a", "6587"],
 "section": "0002 - axle-stud-brick.ldr",
 "model": "examples/techniques/0002-axle-side-stud/model.mpd",
 "model_sha256": "6f2811b8accd8b4ccd98c3071381d72a493e8bb255c533eaaba616dfc293e627",
 "parts_digest": "1bdf04b945d620b0",
 "preview": "examples/techniques/0002-axle-side-stud/image.png",
 "source": "https://brick.camp/entry/axle-3-stud-in-technic-brick/"
}]
```
