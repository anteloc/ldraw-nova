# Floor of round discs from inverted turntable tops

![Floor of round discs from inverted turntable tops](image.png)

- **Need:** a floor or wall texture of large round discs with small dots
- **How it works:** Nine 1 x 1 round plates sit on every second stud of a 6 x 6 plate. Nine turntable tops lie upside down between them, each centred over a bare stud with its own studs down in the gaps, so they rest there without clicking on.
- **Numbers:** 3 x 3 discs at 40 LDU pitch and 3 x 3 round plates at 40 LDU pitch, shifted 20 LDU in both directions from the discs. Base 6 x 6 studs (120 x 120 LDU).
- **Key parts:** 3679 turned upside down, forms a large round disc with a centre knob; 6141 spacer and small dot between the discs; 3958 6 x 6 base
- **Mount:** Set the 6 x 6 base on studs like any plate; the discs and dots face up.
- **Adapt:** Extend the 40 LDU repeat over a larger base in both directions. Colour discs and dots differently for a pattern.
- **Care:** The discs are not clicked onto any stud, and edge discs can overhang the base slightly.

## Place it

```json
"assets": ["../../examples/techniques/0157-turntable-disc-floor/model.mpd"]

{"id": "turntable-disc-floor", "ref": "0157.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [10, 8, 10]}}
```

Its colours: 7 Light_Grey, 0 Black. Add `"recolour": {"7": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0157.ldr` | result | Black 6 x 6 plate covered with nine inverted turntable tops and nine round plates. | `"on": {"socket_at": [10, 8, 10]}`; 36 undersides fit a host |

Source: [brick.camp 0157](https://brick.camp/entry/turntable-2x2-plate-top-on-plate/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0157",
 "title": "Floor of round discs from inverted turntable tops",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a floor or wall texture of large round discs with small dots. Nine 1 x 1 round plates sit on every second stud of a 6 x 6 plate. Nine turntable tops lie upside down between them, each centred over a bare stud with its own studs down in the gaps, so they rest there without clicking on.",
 "aliases": ["technique:0157"],
 "families": ["technique", "surfaces"],
 "subjects": ["round tile floor pattern", "circles texture on wall", "ornate paving", "machine panel with dials", "loose round parts between studs", "upside down turntable", "dotted surface", "decorative ceiling"],
 "techniques": [],
 "key_parts": ["3679", "3958", "6141"],
 "section": "0157.ldr",
 "model": "examples/techniques/0157-turntable-disc-floor/model.mpd",
 "model_sha256": "351ed1f59c54206714c4c62b735c2a8b1e0bb1cd410806b912520dc48ab05173",
 "parts_digest": "1ad4bd722dfd3204",
 "preview": "examples/techniques/0157-turntable-disc-floor/image.png",
 "source": "https://brick.camp/entry/turntable-2x2-plate-top-on-plate/"
}]
```
