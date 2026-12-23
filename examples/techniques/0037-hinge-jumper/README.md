# Hinge pairs give a half-stud offset like a jumper

![Hinge pairs give a half-stud offset like a jumper](image.png)

- **Need:** shift studs half a stud sideways using hinge parts
- **How it works:** One 1 x 2 part is hinged by the finger on its end to the middle of a 2-wide side or face of the other part. Held straight, its single stud row runs centred between the other part's stud columns, 10 LDU off the grid.
- **Numbers:** Offset 10 LDU (half a stud). Centre-to-centre along the hinge direction: 60 LDU for the brick pair 30365 and 30389b, 50 LDU for the plate pairs.
- **Key parts:** 30365 1 x 2 hinge brick, finger on end; 30389b 2 x 2 hinge brick it centres on; 30364 1 x 2 hinge brick, single finger on end; 40902 2 x 2 hinge brick, dual finger; 44302a 1 x 2 plate, fingers on end; 44567a 1 x 2 plate, finger on side; 44301a 1 x 2 plate, finger on end; 60471 1 x 2 plate, fingers on side; 4276b 1 x 2 plate, 2 fingers; 2452 1 x 2 plate, 3 fingers on side
- **Mount:** Each pair takes studs and undersides on both halves; fix one half on the grid and build on the other, which sits half a stud across. Studs are up.
- **Adapt:** Pick the pair by height: hinge bricks for brick height, hinge plates for plate height. Keep the hinge straight for the pure offset, or turn it to set an angle too.
- **Care:** The hinge can swing, so anchor the far end if the offset must stay straight.

## Place it

```json
"assets": ["../../examples/techniques/0037-hinge-jumper/model.mpd"]

{"id": "hinge-jumper", "ref": "0037 - hinge-brick-jumper.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-38.536, 24, 33.536]}}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0037 - hinge-brick-jumper.ldr` | result | Locking hinge bricks: 1 x 2 single width on a 2 x 2, half a stud sideways. | `"on": {"socket_at": [-38.536, 24, 33.536]}`; 4 undersides fit a host; keep X -10 to 30, Z -90 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0037 - hinge-brick-jumper-reversed.ldr` | variant | Same with finger sides swapped: 30364 on the dual-finger 2 x 2 brick. | `"on": {"socket_at": [-98.536, 24, -26.464]}`; 4 undersides fit a host; keep X -10 to 30, Z -90 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0037 - hinge-plate-jumper-vertical.ldr` | variant | 1 x 2 locking hinge plates, end finger joined to side finger. | `"on": {"socket_at": [55, 8, -117.929]}`; 2 undersides fit a host; keep X -20 to 20, Z -10 to 70 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0037 - hinge-plate-jumper-nine-position.ldr` | variant | 1 x 2 locking plates 60471 and 44301a joined end to side. | `"on": {"socket_at": [-15, 8, -117.929]}`; 2 undersides fit a host; keep X -10 to 30, Z -70 to 10 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0037 - hinge-plate-jumper-fingers.ldr` | variant | Non-locking 2-finger and 3-finger 1 x 2 hinge plates. | `"on": {"socket_at": [52.929, 8, -10]}`; 2 undersides fit a host; keep X -20 to 20, Z -10 to 70 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0037](https://brick.camp/entry/hinge-as-jumper/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0037",
 "title": "Hinge pairs give a half-stud offset like a jumper",
 "kind": "technique",
 "scope": "construction",
 "lesson": "shift studs half a stud sideways using hinge parts. One 1 x 2 part is hinged by the finger on its end to the middle of a 2-wide side or face of the other part. Held straight, its single stud row runs centred between the other part's stud columns, 10 LDU off the grid.",
 "aliases": ["technique:0037"],
 "families": ["technique", "offsets"],
 "subjects": ["half stud offset", "centre a 1 wide part on 2 wide", "jumper plate alternative", "off grid shift", "offset using hinges", "move studs sideways half a stud", "inline narrow extension", "brick built jumper"],
 "techniques": ["stud shift 10"],
 "key_parts": ["2452", "30364", "30365", "30389b", "40902", "4276b", "44301a", "44302a", "44567a", "60471"],
 "section": "0037 - hinge-brick-jumper.ldr",
 "model": "examples/techniques/0037-hinge-jumper/model.mpd",
 "model_sha256": "426b368e1d4096aa2a0a59b720915016c9c2520f8b4811079f65de3b1b7813cc",
 "parts_digest": "9850b87efadc4443",
 "preview": "examples/techniques/0037-hinge-jumper/image.png",
 "source": "https://brick.camp/entry/hinge-as-jumper/"
}]
```
