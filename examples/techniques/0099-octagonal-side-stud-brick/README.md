# Octagonal brick with studs on one side

![Octagonal brick with studs on one side](image.png)

- **Need:** a tall narrow brick with many studs facing sideways
- **How it works:** This is one octagonal 2 x 2 brick with side studs: a single part that gives studs sideways on one face as well as on top. It is shown from two angles.
- **Numbers:** 2 x 2 studs (40 x 40 LDU), 80 LDU high (3.333 bricks); 8 side studs on one face at 90 degrees to the 4 top studs.
- **Key parts:** 6042 octagonal brick whose side face carries two columns of studs
- **Mount:** Stands on its underside; 4 hollow studs on top and 8 hollow studs on one side are free.
- **Adapt:** Stack or place several around a centre to face side studs in more directions, turning each by 90 degrees.

## Place it

```json
{"id": "octagonal-side-stud-brick", "ref": "6042.dat", "colour": 15, "on": {"to": "SUPPORT", "stud": 0}}
```

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `6042.dat` | result | the brick showing its side with eight studs | a part: `part 6042` lists its studs and undersides |
| `6042.dat` | other view | the same brick turned to show the plain bevelled faces | a part: `part 6042` lists its studs and undersides |

Source: [brick.camp 0099](https://brick.camp/entry/brick-octagonal-with-sidestuds/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0099",
 "title": "Octagonal brick with studs on one side",
 "kind": "technique",
 "scope": "construction",
 "lesson": "a tall narrow brick with many studs facing sideways. This is one octagonal 2 x 2 brick with side studs: a single part that gives studs sideways on one face as well as on top. It is shown from two angles.",
 "aliases": ["technique:0099"],
 "families": ["technique", "directions"],
 "subjects": ["sideways studs tall brick", "column with side studs", "octagonal pillar", "attach panel to side of post", "snot brick 2x2 tall", "bevelled tower block", "greeble column"],
 "techniques": ["stud tilt 90"],
 "key_parts": ["6042"],
 "section": "6042.dat",
 "model": "examples/techniques/0099-octagonal-side-stud-brick/model.mpd",
 "model_sha256": "3877f9184ac596e54a75c5897767ca77bfd14a1b6a83dd5fc28b242f1afa3ee6",
 "parts_digest": "19e1b5c8225bb2a2",
 "preview": "examples/techniques/0099-octagonal-side-stud-brick/image.png",
 "source": "https://brick.camp/entry/brick-octagonal-with-sidestuds/"
}]
```
