# Clip onto a bar for a half-stud offset

![Clip onto a bar for a half-stud offset](image.png)

- **Need:** centre a 1x1 part on a 1x2 part sideways
- **How it works:** A 1x1 part with a clip or bar grips the bar or clip centred on a 1x2 part beside it. The bar lies on the 1x2 part's middle, so the 1x1 part sits half a stud off the grid.
- **Numbers:** Shift 10 LDU sideways. Part centres 40 LDU apart front to back; overall 3 studs deep by 2 wide. In the vertical thin-clip pair the clip plate sits 8 LDU higher than the bar plate.
- **Key parts:** 6019 1x1 plate with horizontal clip; 2540 1x2 plate with handle bar; 4085b 1x1 plate with vertical thin clip; 4623 1x2 plate with vertical bar; 60476 1x1 brick with horizontal clip; 30236 1x2 brick with handle; 2921 1x1 brick with handle; 30237 1x2 brick with vertical clip
- **Mount:** The 1x2 part mounts normally by stud and underside; the 1x1 part's top stud is free and centred half a stud across.
- **Adapt:** Choose plate or brick height; a horizontal bar lets the 1x1 part swing, a vertical one lets it turn and slide in height.
- **Care:** The joint can rotate. The data finds only the horizontal clip joints; the vertical pairs are fitted as shown.

## Place it

```json
"assets": ["../../examples/techniques/0030-clip-bar-jumper/model.mpd"]

{"id": "clip-bar-jumper", "ref": "0030 - plate-clip-horizontal.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-10, 8, 20]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0030 - plate-clip-horizontal.ldr` | result | 1x1 clip plate held on the horizontal handle of a 1x2 plate. | `"on": {"socket_at": [-10, 8, 20]}`; 2 undersides fit a host; other parts reach 2 LDU past it, so join through a 1 x 1 round plate (85861) |
| `0030 - plate-clip-vertical.ldr` | variant | 1x1 vertical clip plate on a 1x2 plate's vertical bar. | `"on": {"socket_at": [-60, 8, -50]}`; 2 undersides fit a host; keep X -10 to 30, Z -26 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0030 - brick-clip-horizontal.ldr` | variant | 1x1 clip brick held on the handle of a 1x2 brick. | `"on": {"socket_at": [-80, 24, 80]}`; 2 undersides fit a host; keep X -10 to 30, Z -50 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0030 - brick-handle-vertical.ldr` | variant | 1x1 handle brick held in the vertical clip of a 1x2 brick. | `"on": {"socket_at": [-140, 24, 20]}`; 2 undersides fit a host; keep X -10 to 30, Z -50 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0030](https://brick.camp/entry/handle-with-clip-as-jumper/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0030",
 "title": "Clip onto a bar for a half-stud offset",
 "kind": "technique",
 "scope": "construction",
 "lesson": "centre a 1x1 part on a 1x2 part sideways. A 1x1 part with a clip or bar grips the bar or clip centred on a 1x2 part beside it. The bar lies on the 1x2 part's middle, so the 1x1 part sits half a stud off the grid.",
 "aliases": ["technique:0030"],
 "families": ["technique", "offsets"],
 "subjects": ["half stud offset", "jumper without jumper plate", "centre one stud on two", "clip and bar connection", "hinged small detail", "offset greeble on wall", "swinging lamp or handle", "gap of one stud between parts"],
 "techniques": ["stud shift 10"],
 "key_parts": ["2540", "2921", "30236", "30237", "4085b", "4623", "6019", "60476"],
 "section": "0030 - plate-clip-horizontal.ldr",
 "model": "examples/techniques/0030-clip-bar-jumper/model.mpd",
 "model_sha256": "32b71715b283ac67ca5dde165d530250b97f990e78f9731f8eefaaff68c34846",
 "parts_digest": "9fbdf42c236fc009",
 "preview": "examples/techniques/0030-clip-bar-jumper/image.png",
 "source": "https://brick.camp/entry/handle-with-clip-as-jumper/"
}]
```
