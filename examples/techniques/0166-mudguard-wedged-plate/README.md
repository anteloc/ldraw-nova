# Mudguard arch wedged into an upside-down plate

![Mudguard arch wedged into an upside-down plate](image.png)

- **Need:** hold the loose ends of a mudguard arch on a model
- **How it works:** The two free ends of the mudguard arch are pushed into the hollow underside of a 1x6 plate, which is flipped so its studs point away from the mudguard's studs. No stud joint is used: the ends are wedged between the walls and tubes of the plate.
- **Numbers:** Plate turned 180 degrees from the mudguard. Plate 120 x 20 LDU; assembly about 6 studs long, 3 deep and 2 bricks tall.
- **Key parts:** 50745 4 x 2.5 x 2 car mudguard whose thin arch ends get wedged; 3666 1x6 plate whose hollow underside grips the arch ends
- **Mount:** The mudguard's 2x2 block has free studs on top facing up. The inverted plate's studs face down for attaching parts below.
- **Adapt:** Keep the plate a 1x6 so the arch ends fall inside its hollow. Mirror it for the other side of a vehicle.
- **Care:** Friction wedge only, not a normal connection.

## Place it

```json
"assets": ["../../examples/techniques/0166-mudguard-wedged-plate/model.mpd"]

{"id": "mudguard-wedged-plate", "ref": "0166.ldr", "colour": 15, "under": {"to": "SUPPORT", "socket": 0, "stud_at": [-10, 57, 25], "stud_axis": "+Y"}}
```

Its colours: 8 Dark_Grey, 25 Orange. Add `"recolour": {"8": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0166.ldr` | result | A mudguard with its arch ends wedged under an inverted 1x6 plate. | `"under": {"stud_at": [-10, 57, 25], "stud_axis": "+Y"}`; 6 studs fit a host |

Source: [brick.camp 0166](https://brick.camp/entry/mudguard-in-plate/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0166",
 "title": "Mudguard arch wedged into an upside-down plate",
 "kind": "technique",
 "scope": "construction",
 "lesson": "hold the loose ends of a mudguard arch on a model. The two free ends of the mudguard arch are pushed into the hollow underside of a 1x6 plate, which is flipped so its studs point away from the mudguard's studs. No stud joint is used: the ends are wedged between the walls and tubes of the plate.",
 "aliases": ["technique:0166"],
 "families": ["technique", "directions"],
 "subjects": ["car wheel arch", "secure mudguard ends", "fender attached at bottom", "side skirt under wheel arch", "vehicle wheel well", "arch wedged in plate", "running board below wheel arch", "truck fender"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["3666", "50745"],
 "section": "0166.ldr",
 "model": "examples/techniques/0166-mudguard-wedged-plate/model.mpd",
 "model_sha256": "b3fa0b2937456ce6bf4809d186fd4383c94ce5797ae952211c1f65f5516ad800",
 "parts_digest": "5f24f6462c6f411d",
 "preview": "examples/techniques/0166-mudguard-wedged-plate/image.png",
 "source": "https://brick.camp/entry/mudguard-in-plate/"
}]
```
