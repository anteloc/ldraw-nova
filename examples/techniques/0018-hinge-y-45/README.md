# Lock two arms at 45 degrees from a centre stem

![Lock two arms at 45 degrees from a centre stem](image.png)

- **Need:** two walls branching in a Y at 45 degrees each
- **How it works:** Two dual-finger hinge bricks sit turned 45 degrees either way on a round-corner 4x4 plate, whose studs hold them. Their fingers mesh with the single fingers of two hinge bricks laid on their sides back to back, forming the stem.
- **Numbers:** Arms turned 45 degrees each way, 90 degrees between them. Stem 48 LDU wide and 40 long with studs facing left and right (tilted 90 degrees). Listed size 6 x 6 studs, 4 plates. 5 parts.
- **Key parts:** 30540 the two angled arms with horizontal dual fingers; 30364 single finger bricks on their sides forming the stem; 30565 round-corner 4x4 plate that fixes the 45 degree arms
- **Mount:** Arm studs face up, stem studs face left and right, and the plate underside is free. The stem bricks are held only by the hinge fingers.
- **Adapt:** The hinge locks in steps, so arms can take other click angles without the plate; the 45 degree plate fit needs exactly these hinge positions.
- **Care:** Only one arm's joint to the plate was detected; the other arm is mirrored to within 0.4 LDU.

## Place it

```json
"assets": ["../../examples/techniques/0018-hinge-y-45/model.mpd"]

{"id": "hinge-y-45", "ref": "0018.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-41.628, 33, -22.83], "roll": 45.0}}
```

Its colours: 14 Yellow, 25 Orange, 4 Red. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0018.ldr` | result | Y-shaped joint: two arms at 45 degrees over a rounded plate. | `"on": {"socket_at": [-41.628, 33, -22.83], "roll": 45.0}`; 11 undersides fit a host; keep X -30 to 50, Z -30 to 50 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |

Source: [brick.camp 0018](https://brick.camp/entry/hinge-bricks-1x2-locking-y/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0018",
 "title": "Lock two arms at 45 degrees from a centre stem",
 "kind": "technique",
 "scope": "construction",
 "lesson": "two walls branching in a Y at 45 degrees each. Two dual-finger hinge bricks sit turned 45 degrees either way on a round-corner 4x4 plate, whose studs hold them. Their fingers mesh with the single fingers of two hinge bricks laid on their sides back to back, forming the stem.",
 "aliases": ["technique:0018"],
 "families": ["technique", "angles"],
 "subjects": ["45 degree wall angle", "Y junction", "two walls splitting from one", "V shaped branch", "ship bow or nose angle", "octagon corner", "angled wings from a centre", "locking hinge angle"],
 "techniques": ["stud turn 45", "stud tilt 90", "stud tilt 180"],
 "key_parts": ["30364", "30540", "30565"],
 "section": "0018.ldr",
 "model": "examples/techniques/0018-hinge-y-45/model.mpd",
 "model_sha256": "8743a89e09af57052b08a8b32444194331de4e053679580cb1ceca72ce4c595f",
 "parts_digest": "5a4494504e8affdc",
 "preview": "examples/techniques/0018-hinge-y-45/image.png",
 "source": "https://brick.camp/entry/hinge-bricks-1x2-locking-y/"
}]
```
