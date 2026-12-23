# Six-way bar hub with sleeved arms

![Six-way bar hub with sleeved arms](image.png)

- **Need:** arms pointing in all six directions from one small centre
- **How it works:** A 3L bar passes through the axle hole of a hub with four short bars, giving six bar ends at right angles. A 3/4 pin goes on each end and a round pin joiner slides over each pin to make six equal sleeved arms.
- **Numbers:** Six arms at 90 degrees. Pin centres 22 LDU from the hub centre, joiner centres 42 LDU from it. About 6 studs across on each of the three axes.
- **Key parts:** 68888 central hub with four bars and an axle hole; 87994 3L bar through the hub that makes the up and down arms; 32002 3/4 pin on each bar end; 62462 round pin joiner that sleeves each pin and lengthens the arm
- **Mount:** The outer ends of the six pin joiners are open and take pins. The hub can be turned any way up.
- **Adapt:** Leave out the up and down arms for a flat cross. Lengthen or shorten all arms together by changing what sleeves the pins; keep the arms equal for a symmetrical star.
- **Care:** The author marks this design as one that could be improved.

## Place it

```json
"assets": ["../../examples/techniques/0208-six-arm-hub/model.mpd"]

{"id": "six-arm-hub", "ref": "0208.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 19 Tan, 40 Trans_Brown, 70 Reddish_Brown. Add `"recolour": {"19": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0208.ldr` | result | Central bar hub with six identical pin and joiner arms. | see Mount: no free stud or underside that a host can reach |

Source: [brick.camp 0208](https://brick.camp/entry/six-sided-bar-hub-core/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0208",
 "title": "Six-way bar hub with sleeved arms",
 "kind": "technique",
 "scope": "construction",
 "lesson": "arms pointing in all six directions from one small centre. A 3L bar passes through the axle hole of a hub with four short bars, giving six bar ends at right angles. A 3/4 pin goes on each end and a round pin joiner slides over each pin to make six equal sleeved arms.",
 "aliases": ["technique:0208"],
 "families": ["technique", "directions"],
 "subjects": ["six sided core", "3D star", "cube puzzle centre", "rotating puzzle core", "jack shape", "arms in every direction", "space station hub"],
 "techniques": ["star 6"],
 "key_parts": ["32002", "62462", "68888", "87994"],
 "section": "0208.ldr",
 "model": "examples/techniques/0208-six-arm-hub/model.mpd",
 "model_sha256": "94eb93fd9b8678ea50e38a538af67260458169a5231d47e2861fc9a7c3591e68",
 "parts_digest": "f3f4d6330b125f18",
 "preview": "examples/techniques/0208-six-arm-hub/image.png",
 "source": "https://brick.camp/entry/six-sided-bar-hub-core/"
}]
```
