# Real size

A photo has no size. If the user knows one length, or you can estimate it, such as a door leaf of about 2000 mm, divide it by its pixels, and draw at a standard scale:

```python
house = p.Photo(photo_path, mm_per_px=2000 / (4340 - 2355))  # p is x2cad.photo
# ... the traces and the Plot
view = house.fit(plot, scale=1 / 10)
```

Then `to-dxf` with `--scale 1:10` writes the door 2000 mm high instead of 200.

The outline keeps the perspective of the photo, so sizes are right only near the length you measured, and only if the camera faced the part. Say so to the user. If you know more sizes, make a measured drawing (see `references/measurement.md`) instead.
