# Tool holder as a core with attachments on many sides

![Tool holder as a core with attachments on many sides](image.png)

- **Need:** a tiny core to attach round parts in many directions
- **How it works:** The tool holder has full studs at both ends and underneath, and bar-size posts on top, at the sides and below. Round 1 x 1 bricks take a stud in their underside, or turned round a post in their hollow stud.
- **Numbers:** Attachment directions at 90 and 180 degrees; holder 40 LDU long; end rounds reach 44 LDU from the centre to their top face; side bars 8 LDU below the holder's origin.
- **Key parts:** 2516 small core with studs and bars pointing several ways; 3062b 1 x 1 round bricks showing each attachment point
- **Mount:** Any stud or bar of the holder can be the anchor: put a stud into an underside, or hold a bar in a clip or hollow stud. The others stay free.
- **Adapt:** Swap the round bricks for tiles, cones or plates. Offsets between attachment points are fixed by the holder.
- **Care:** The posts on top are thinner than studs: only parts with a hollow stud or a bar hole fit there.

## Place it

```json
"assets": ["../../examples/techniques/0074-tool-holder-multi-direction/model.mpd"]

{"id": "tool-holder-multi-direction", "ref": "0074 - tool-holder-multi-direction.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-50, -28, -20], "socket_axis": [0.0, -0.999999, 0.0]}}
```

Its colours: 57 Trans_Orange, 14 Yellow. Add `"recolour": {"57": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0074 - tool-holder-multi-direction.ldr` | result | Holder with round bricks on top, both ends and underneath. | `"on": {"socket_at": [-50, -28, -20], "socket_axis": [0.0, -0.999999, 0.0]}`; 2 undersides fit a host |
| `0074 - tool-holder-side-bars.ldr` | variant | Holder with round bricks on both side bars and the lower bar. | `"on": {"socket_at": [42.263, 48, 27.322]}`; 1 underside fits a host |
| `2516.dat` | aid | The holder alone to show its studs and bars. | a part: `part 2516` lists its studs and undersides |

Source: [brick.camp 0074](https://brick.camp/entry/minifig-tool-holder/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0074",
 "title": "Tool holder as a core with attachments on many sides",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a tiny core to attach round parts in many directions. The tool holder has full studs at both ends and underneath, and bar-size posts on top, at the sides and below. Round 1 x 1 bricks take a stud in their underside, or turned round a post in their hollow stud.",
 "aliases": ["technique:0074"],
 "families": ["technique", "directions"],
 "subjects": ["attach in all directions", "tiny SNOT core", "greeble or engine detail", "chainsaw body", "sideways and downward mounting", "small spaceship thrusters", "multi way connector", "mechanical gadget"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["2516", "3062b"],
 "section": "0074 - tool-holder-multi-direction.ldr",
 "model": "examples/techniques/0074-tool-holder-multi-direction/model.mpd",
 "model_sha256": "90bb8ecdcd503233aef9e39916b62618b1cac111652c4dfe1aaab5f683428031",
 "parts_digest": "5f988ff7b903c9b5",
 "preview": "examples/techniques/0074-tool-holder-multi-direction/image.png",
 "source": "https://brick.camp/entry/minifig-tool-holder/"
}]
```
