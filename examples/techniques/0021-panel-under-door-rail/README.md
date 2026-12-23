# Clamp a panel by its lip under a door rail

![Clamp a panel by its lip under a door rail](image.png)

- **Need:** hold a panel over an upside-down plate without using studs
- **How it works:** The thin bottom lip of a 1x2x2 panel rests on an upside-down 2x2 plate. A 1x2 plate and a door rail plate, stacked upside down beside it, put the rail flange over the lip and clamp it.
- **Numbers:** Studs of the plates tilted 180 degrees. Footprint 40 x 40 LDU; height 56 LDU (7 plates). Panel covers one stud row, the plate stack the other. 4 parts.
- **Key parts:** 4864b 1x2x2 panel whose bottom lip is clamped; 32028 door rail plate whose flange hooks over the lip; 3023b 1x2 spacer plate setting the rail height; 3022 2x2 inverted base under panel and stack
- **Mount:** The panel top offers two hollow studs facing up; the base plate offers studs facing down. The upside-down rail plate shows its sockets on top.
- **Adapt:** Longer panels, rails and plates can widen it; keep the single 1x2 plate spacer between base and rail.
- **Care:** The panel has no stud joint; only the rail holds it.

## Place it

```json
"assets": ["../../examples/techniques/0021-panel-under-door-rail/model.mpd"]

{"id": "panel-under-door-rail", "ref": "0021 - panel-under-door-rail.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [10, 24, -10]}}
```

Its colours: 25 Orange, 14 Yellow, 4 Red. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0021 - panel-under-door-rail.ldr` | result | Panel held on the inverted plates by the door rail. | `"under": {"stud_at": [10, 24, -10]}`; 2 studs fit a host |
| `0021 - panel-exploded.ldr` | exploded view | Panel, base, spacer and rail pulled apart. | – |

Source: [brick.camp 0021](https://brick.camp/entry/panel-under-doorrail/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0021",
 "title": "Clamp a panel by its lip under a door rail",
 "kind": "technique",
 "scope": "construction",
 "lesson": "hold a panel over an upside-down plate without using studs. The thin bottom lip of a 1x2x2 panel rests on an upside-down 2x2 plate. A 1x2 plate and a door rail plate, stacked upside down beside it, put the rail flange over the lip and clamp it.",
 "aliases": ["technique:0021"],
 "families": ["technique", "offsets"],
 "subjects": ["panel on upside down plate", "clamp thin lip", "door rail trick", "attach panel without studs", "underside to underside connection", "offset wall panel", "inverted base with upright wall"],
 "techniques": ["stud tilt 180", "stud shift"],
 "key_parts": ["3022", "3023b", "32028", "4864b"],
 "section": "0021 - panel-under-door-rail.ldr",
 "model": "examples/techniques/0021-panel-under-door-rail/model.mpd",
 "model_sha256": "90a6b8a48be2f284bab9f6e32967fa1297f94040b3b74071c658d9d082e49656",
 "parts_digest": "714c2c11b9c2d25f",
 "preview": "examples/techniques/0021-panel-under-door-rail/image.png",
 "source": "https://brick.camp/entry/panel-under-doorrail/"
}]
```
