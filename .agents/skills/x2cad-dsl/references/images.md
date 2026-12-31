# PNG images of other sizes

`draw --final` keeps the page margins and makes the longer side 3000 pixels, which is enough for most requests. For another size, convert the `.hgl` of the finished drawing:

```sh
uv run x2cad to-img out/name/name.hgl -o out/name/name.png --page-size-mm 120 80 --width-px 1600
```

Give `--page-size-mm` the size of the `Plot`, which the summary prints, to keep the margins. Without it, the image is cropped to the ink. This replaces `name.png`, and the next `draw` replaces it back, so convert again after a fix.

| Option | Image size |
| --- | --- |
| None | The longer side is 3000 pixels, whatever the size of the drawing |
| `--width-px 1600` or `--height-px 900` | That side in pixels. The other follows. |
| `--width-px 1920 --height-px 1080` | Exactly that, with the drawing centered on white |
| `--scale 1:50 --dpi 300` | For printing at that scale. `--scale 1:1` is true size. |

- Look at the image before you deliver it. If small text is hard to read, make the image larger. Text needs about 10 pixels of height: on a 420 mm wide sheet, 1.8 mm text gets 13 at the default size, but only 5 at `--width-px 1200`.
- `to-img` also converts `.svg` and `.dxf` files. SVG needs the native Cairo library.

## Which files to keep

Always keep the script, because `draw` rebuilds the rest from it. Then decide about the `.hgl` file:

- **Keep it** if the user mentioned HPGL, a plotter, CAD or later changes, if you edited it by hand, or if no script can draw it again. When in doubt, keep it.
- **Delete it**, with `name-grid.png`, if the user only wanted a picture.
- Never delete an `.hgl` file that you did not generate. Tell the user which files are left.
