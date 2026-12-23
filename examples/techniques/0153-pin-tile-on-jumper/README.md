# Pin tile on jumper gives an offset upward socket

![Pin tile on jumper gives an offset upward socket](image.png)

- **Need:** Attach an upside-down part half a stud off the grid
- **How it works:** A round tile with a pin is turned over and its pin pushes into the hollow centre stud of a jumper plate. The tile's underside now faces up and accepts a downward stud, centred on the jumper and so half a stud off the grid.
- **Numbers:** Turned 180 degrees. Shift 10 LDU in one direction on the 1x2 jumper, in both on the 2x2. 24 LDU (one brick) from jumper bottom to tile top.
- **Key parts:** 20482 round tile with pin, turned over to offer a socket upward; 3794b 1x2 jumper with a hollow centre stud; 87580 2x2 jumper with a hollow centre stud
- **Mount:** The jumper underside sits on normal studs; the tile's underside on top takes one stud from an upside-down part.
- **Adapt:** Choose the 1x2 jumper for a shift in one direction or the 2x2 for two.
- **Care:** The round tile can turn on its pin.

## Place it

```json
"assets": ["../../examples/techniques/0153-pin-tile-on-jumper/model.mpd"]

{"id": "pin-tile-on-jumper", "ref": "0153 - pin-tile-on-1x2.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 60, 10]}}
```

Its colours: 7 Light_Grey, 14 Yellow. Add `"recolour": {"7": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0153 - pin-tile-on-1x2.ldr` | result | Upside-down pin tile plugged into a 1x2 jumper. | `"on": {"socket_at": [-10, 60, 10]}`; 2 undersides fit a host |
| `0153 - pin-tile-on-2x2.ldr` | variant | Upside-down pin tile plugged into a 2x2 jumper. | `"on": {"socket_at": [-65, 60, -50]}`; 4 undersides fit a host |

Source: [brick.camp 0153](https://brick.camp/entry/tile-1x1-with-pin-in-jumper/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0153",
 "title": "Pin tile on jumper gives an offset upward socket",
 "kind": "technique",
 "scope": "construction",
 "lesson": "Attach an upside-down part half a stud off the grid. A round tile with a pin is turned over and its pin pushes into the hollow centre stud of a jumper plate. The tile's underside now faces up and accepts a downward stud, centred on the jumper and so half a stud off the grid.",
 "aliases": ["technique:0153"],
 "families": ["technique", "directions"],
 "subjects": ["upside down on top", "half stud offset reverse", "stud-down attachment", "centred inverted part", "pin in jumper", "mount a canopy from above", "small pivot on a plate"],
 "techniques": ["stud tilt 180"],
 "key_parts": ["20482", "3794b", "87580"],
 "section": "0153 - pin-tile-on-1x2.ldr",
 "model": "examples/techniques/0153-pin-tile-on-jumper/model.mpd",
 "model_sha256": "e19b237a1491192d50aaa9b7f4e1ccfc6321fe329e2271c5305c589373d45fe9",
 "parts_digest": "038b3a3e7b217eda",
 "preview": "examples/techniques/0153-pin-tile-on-jumper/image.png",
 "source": "https://brick.camp/entry/tile-1x1-with-pin-in-jumper/"
}]
```
