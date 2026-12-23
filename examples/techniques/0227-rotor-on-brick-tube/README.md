# Rotor holder turns to any angle on upturned brick

![Rotor holder turns to any angle on upturned brick](image.png)

- **Need:** a plate cross that can be turned to any angle on a brick
- **How it works:** The round rotor holder under a four-blade propeller presses onto the tube in the underside of an upside-down 2 x 2 brick. The joint is round, so the blades can be turned to any angle while the brick stays square.
- **Numbers:** Any turning angle; shown at 15 degrees. Propeller diameter 5 studs (100 LDU) on a 2 x 2 brick (40 x 40 x 24 LDU). About 4 plates (32 LDU) high without studs. Brick studs point down, propeller studs point up.
- **Key parts:** 3461 four-blade propeller whose rotor holder grips the brick tube; 3003 2 x 2 brick, upside down, offering its central tube
- **Mount:** The brick's studs point down and plug into the model below as sockets would receive them; the eight studs on the propeller arms face up and are free.
- **Adapt:** Turn the arms to the angle needed; any larger brick with a round underside tube should serve as the base.
- **Care:** The holder and the brick tube share space in the model, as a press fit.

## Place it

```json
"assets": ["../../examples/techniques/0227-rotor-on-brick-tube/model.mpd"]

{"id": "rotor-on-brick-tube", "ref": "0227.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [110.681, -56.094, -84.824], "roll": 75.0}}
```

Its colours: 0 Black, 2 Green. Add `"recolour": {"0": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0227.ldr` | result | Four-arm studded propeller seated in the underside of an inverted 2 x 2 brick. | `"under": {"stud_at": [110.681, -56.094, -84.824], "roll": 75.0}`; 8 studs fit a host |

Source: [brick.camp 0227](https://brick.camp/entry/propeller-with-rotor-holder-on-brick-tube/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0227",
 "title": "Rotor holder turns to any angle on upturned brick",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a plate cross that can be turned to any angle on a brick. The round rotor holder under a four-blade propeller presses onto the tube in the underside of an upside-down 2 x 2 brick. The joint is round, so the blades can be turned to any angle while the brick stays square.",
 "aliases": ["technique:0227"],
 "families": ["technique", "angles"],
 "subjects": ["rotate plate to any angle", "adjustable turned cross", "studs on both sides", "propeller mounted without pin", "swivel on top of brick", "off-angle star shape", "windmill or fan", "reverse stud direction"],
 "techniques": ["stud tilt 180", "stud turn"],
 "key_parts": ["3003", "3461"],
 "section": "0227.ldr",
 "model": "examples/techniques/0227-rotor-on-brick-tube/model.mpd",
 "model_sha256": "c8f3ffa1f7edf286697db4f46be65fa182e4c216485c5d6884fd9ff6aae4a259",
 "parts_digest": "c454a02a29635fee",
 "preview": "examples/techniques/0227-rotor-on-brick-tube/image.png",
 "source": "https://brick.camp/entry/propeller-with-rotor-holder-on-brick-tube/"
}]
```
