# Clip slides along a handle or bar

![Clip slides along a handle or bar](image.png)

- **Need:** a small part that slides sideways and stops at the ends
- **How it works:** A plate with a U-clip snaps around a handle or bar and can slide along it or turn around it. The handle's end posts, or two light-clip plates holding a 4L bar, stop the travel.
- **Numbers:** Clip plate axis sits 40 LDU (2 studs) from the holding plate's stud row. Bar version: 4L bar (80 LDU), holder plates 60 LDU apart, about 4 x 3 studs. Handle version: about 2 x 3 studs, 1 plate high.
- **Key parts:** 48336 handle plate: its bar is the short rail; 6019 clip plate that slides; 4081b holds each end of the long bar; 30374 4L bar used as a longer rail
- **Mount:** Fix the handle plate, or the two holder plates, by their undersides or studs; the clip plate's stud and underside carry the moving part. Studs are up.
- **Adapt:** Use a longer bar and move the holders apart for more travel; keep both holders in line and the clip plate 40 LDU from them.
- **Care:** The exact travel is not known.

## Place it

```json
"assets": ["../../examples/techniques/0036-sliding-clip/model.mpd"]

{"id": "sliding-clip", "ref": "0036 - clip-on-handle.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 8, 0]}}
```

Its colours: 25 Orange, 14 Yellow. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0036 - clip-on-handle.ldr` | result | 1 x 1 clip plate sliding on the handle of a 1 x 2 plate. | `"on": {"socket_at": [-10, 8, 0]}`; 2 undersides fit a host; other parts reach 2 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0036 - clip-on-long-bar.ldr` | variant | Clip plate sliding on a 4L bar held by two 1 x 1 light-clip plates. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0036](https://brick.camp/entry/clip-slides-on-handle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0036",
 "title": "Clip slides along a handle or bar",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a small part that slides sideways and stops at the ends. A plate with a U-clip snaps around a handle or bar and can slide along it or turn around it. The handle's end posts, or two light-clip plates holding a 4L bar, stop the travel.",
 "aliases": ["technique:0036"],
 "families": ["technique", "mechanisms"],
 "subjects": ["sliding door", "slider mechanism", "moving part on a rail", "sideways adjustable offset", "sliding hatch or window", "bolt or latch that slides", "travelling carriage on a bar", "fine position between studs"],
 "techniques": ["stud shift"],
 "key_parts": ["30374", "4081b", "48336", "6019"],
 "section": "0036 - clip-on-handle.ldr",
 "model": "examples/techniques/0036-sliding-clip/model.mpd",
 "model_sha256": "2346359c4f80a04dc7e0c6e69ce07f2b6255c5aa4079dc4c872e280ac35f2ae9",
 "parts_digest": "266ef1fd90102b95",
 "preview": "examples/techniques/0036-sliding-clip/image.png",
 "source": "https://brick.camp/entry/clip-slides-on-handle/"
}]
```
