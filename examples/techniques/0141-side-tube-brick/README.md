# Tall brick with sideways tubes in its sides

![Tall brick with sideways tubes in its sides](image.png)

- **Need:** A brick that takes connections from its long side as well as top
- **How it works:** A 2 x 4 brick two bricks high has an open window in its long side with three tubes running crosswise inside. The tubes resemble the tubes under a brick turned on their side, giving a sideways connection while the top keeps its eight studs.
- **Numbers:** 2 x 4 studs (80 x 40 LDU), two bricks (48 LDU) high. 8 hollow studs on top, 3 horizontal tubes, at 90 degrees to the top studs.
- **Key parts:** 6061b single moulded brick with top studs and side tubes
- **Mount:** Mounts like a normal brick with studs up. The tubes face out of the long sides for sideways attachments.
- **Adapt:** Use as a core where a wall needs detail mounted from the side, or set several along a wall; each is 80 LDU long and 48 LDU high.
- **Care:** The tubes sit inside a framed window, so check that a side-mounted part clears the frame.

## Place it

```json
"assets": ["../../examples/techniques/0141-side-tube-brick/model.mpd"]

{"id": "side-tube-brick", "ref": "0141.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-38, 0, 1]}}
```

Its colours: 25 Orange. Add `"recolour": {"25": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0141.ldr` | result | One 2 x 4 brick, two high, with three crosswise tubes seen through its side window. | `"on": {"socket_at": [-38, 0, 1]}`; 8 undersides fit a host |

Source: [brick.camp 0141](https://brick.camp/entry/brick-2x4x2-with-holes-on-sides/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0141",
 "title": "Tall brick with sideways tubes in its sides",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A brick that takes connections from its long side as well as top. A 2 x 4 brick two bricks high has an open window in its long side with three tubes running crosswise inside. The tubes resemble the tubes under a brick turned on their side, giving a sideways connection while the top keeps its eight studs.",
 "aliases": ["technique:0141"],
 "families": ["technique", "directions"],
 "subjects": ["sideways connection in a wall", "brick with holes on the side", "SNOT core brick", "grille or vent opening in a wall", "engine block with pipes", "mount details on side of hull", "window with round tubes"],
 "techniques": ["stud tilt 90", "stud tilt 180"],
 "key_parts": ["6061b"],
 "section": "0141.ldr",
 "model": "examples/techniques/0141-side-tube-brick/model.mpd",
 "model_sha256": "37b6282330c283054fdc8380f423448ef018c7b881b33674dc0332bfdbc8a991",
 "parts_digest": "8fc1c7a911abe585",
 "preview": "examples/techniques/0141-side-tube-brick/image.png",
 "source": "https://brick.camp/entry/brick-2x4x2-with-holes-on-sides/"
}]
```
