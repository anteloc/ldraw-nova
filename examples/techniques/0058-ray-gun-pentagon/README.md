# Pentagon from five minifig ray guns

![Pentagon from five minifig ray guns](image.png)

- **Need:** small five-sided ring or pentagon
- **How it works:** Five ray gun pistols lie on their sides and plug into one another in a loop, the bar grip of one going into the muzzle of the next. The gun's own angle between grip and barrel gives 72 degrees per corner.
- **Numbers:** 5 sides, 72 degrees per gun; gun origins about 35 LDU from the centre and 41 LDU apart. About 6 x 6 studs, 1 stud thick.
- **Key parts:** 87993 pistol whose grip fits the next gun's muzzle
- **Mount:** The hollow round sight openings on the guns face up and down, free to take studs or bars; the ring lies flat.
- **Adapt:** Only five guns close the ring; the size is fixed by the part.
- **Care:** The source says it does not fit any even stud distance. The checks do not recognise a grip in a muzzle as a joint.

## Place it

```json
"assets": ["../../examples/techniques/0058-ray-gun-pentagon/model.mpd"]

{"id": "ray-gun-pentagon", "ref": "0058 - ray-gun-pentagon.ldr", "colour": 15, "at": [0, 0, 0]}
```

Its colours: 14 Yellow, 25 Orange. Add `"recolour": {"14": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0058 - ray-gun-pentagon.ldr` | result | Closed pentagon of five ray guns lying flat. | see Mount: no free stud or underside that a host can reach |
| `87993.dat` | aid | One gun held upright above to show the part. | a part: `part 87993` lists its studs and undersides |

Source: [brick.camp 0058](https://brick.camp/entry/ray-gun-pentagon/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0058",
 "title": "Pentagon from five minifig ray guns",
 "kind": "technique",
 "scope": "construction",
 "lesson": "small five-sided ring or pentagon. Five ray gun pistols lie on their sides and plug into one another in a loop, the bar grip of one going into the muzzle of the next. The gun's own angle between grip and barrel gives 72 degrees per corner.",
 "aliases": ["technique:0058"],
 "families": ["technique", "rings"],
 "subjects": ["pentagon", "five sided ring", "72 degree angle", "star centre", "five point symmetry", "small ornate ring", "sci-fi medallion", "chandelier ring"],
 "techniques": ["polygon 5"],
 "key_parts": ["87993"],
 "section": "0058 - ray-gun-pentagon.ldr",
 "model": "examples/techniques/0058-ray-gun-pentagon/model.mpd",
 "model_sha256": "7ecffd9a8457ab4ebbc977f95a096aa42ac776f975041d7a5933ac3448d181e7",
 "parts_digest": "7b34d8df15dd8a41",
 "preview": "examples/techniques/0058-ray-gun-pentagon/image.png",
 "source": "https://brick.camp/entry/ray-gun-pentagon/"
}]
```
