# Small equilateral triangle filled with cheese slopes

![Small equilateral triangle filled with cheese slopes](image.png)

- **Need:** A tiny solid equilateral triangle with studs facing front
- **How it works:** Three 1x3 bricks face forward at 60 degrees to each other as the sides. Inside, three units of two cheese slopes back to back around a 1x1 plate, each turned 120 degrees, fill the triangle exactly, and three 2x2 corner plates lie behind the corners.
- **Numbers:** 60 degree corners, units 120 degrees apart; brick axes 28.6 LDU from the centre; thickness 32 LDU (brick 24 plus plate 8), studs not counted.
- **Key parts:** 54200 cheese slope, two per unit, filling the inside; 3024 1x1 plate between the two slopes of a unit; 3622 1x3 brick forming one side; 2420 2x2 corner plate behind a corner
- **Mount:** Front is -Z: the side bricks' studs face forward. The corner plates at the back carry studs toward -Z under the bricks, and their undersides face +Z.
- **Adapt:** The inside is sized for three slope units; larger sides need a matching larger filler. Keep the 60 degree sides.
- **Care:** Only one corner plate stud and the upper slope of each unit are recorded as joined; the other parts just fit against each other.

## Place it

```json
"assets": ["../../examples/techniques/0103-cheese-slope-triangle/model.mpd"]

{"id": "cheese-slope-triangle", "ref": "0103 - cheese-slope-triangle.ldr", "colour": 15, "on": {"to": "SUPPORT", "stud": 0, "socket_at": [-107.036, 97, -90.5], "socket_axis": [0.0, 0.0, 0.999999], "roll": 15.0}}
```

Its colours: 15 White, 71 Light_Bluish_Grey, 14 Yellow, 25 Orange. Add `"recolour": {"15": 15}` to change them.

| Section or part | Role | What it is | Join |
|---|---|---|---|
| `0103 - cheese-slope-triangle.ldr` | result | Assembled triangle of three bricks, six cheese slopes and three corner plates | `"on": {"socket_at": [-107.036, 97, -90.5], "socket_axis": [0.0, 0.0, 0.999999], "roll": 15.0}`; 3 undersides fit a host; keep X -70 to 30, Z -71 to 30 around that stud free of other studs, or join through a 1 x 1 round plate (85861) |
| `0103 - triangle-exploded.ldr` | exploded view | The same fifteen parts pulled apart to show units, bricks and plates | – |

Source: [brick.camp 0103](https://brick.camp/entry/cheese-corner-triangle/) by Tobias Buckdahn, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Split into named sections and described here; parts unchanged, old part numbers updated.

```ldraw-knowledge
[{
 "id": "technique-0103",
 "title": "Small equilateral triangle filled with cheese slopes",
 "kind": "technique",
 "scope": "construction",
 "lesson": "A tiny solid equilateral triangle with studs facing front. Three 1x3 bricks face forward at 60 degrees to each other as the sides. Inside, three units of two cheese slopes back to back around a 1x1 plate, each turned 120 degrees, fill the triangle exactly, and three 2x2 corner plates lie behind the corners.",
 "aliases": ["technique:0103"],
 "families": ["technique", "rings"],
 "subjects": ["small triangle shape", "equilateral triangle from cheese slopes", "triangular window or sign", "warning sign triangle", "triangle emblem or logo", "60 degree corner", "triangle facing sideways", "fill a triangular gap"],
 "techniques": ["stud turn 60", "polygon 3"],
 "key_parts": ["2420", "3024", "3622", "54200"],
 "section": "0103 - cheese-slope-triangle.ldr",
 "model": "examples/techniques/0103-cheese-slope-triangle/model.mpd",
 "model_sha256": "881e7a5c95418631719df7fe62f0042302606bc82a04174e9a838df1628c6d01",
 "parts_digest": "927cacd26a017228",
 "preview": "examples/techniques/0103-cheese-slope-triangle/image.png",
 "source": "https://brick.camp/entry/cheese-corner-triangle/"
}]
```
