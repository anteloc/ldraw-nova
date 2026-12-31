# Set up

**Never install anything on your own.** If something is missing, tell the user what it is, why the drawing needs it and how large it is, and let them install it or tell you to.

- **x2cad itself:** `uv run x2cad` is not found. The user finds the steps in the [README](https://github.com/anteloc/x2cad#install).
- **An extra:** x2cad stops with an error that has the command to add it. The other extras stay.
- **The LDraw parts library**, for LEGO: x2cad looks in `LDRAWDIR`, `~/ldraw` and other usual folders, including BrickLink Studio's. If there is none, the error says what to download (137 MB) and where to unzip it.
- **One of these skills:** they use each other, so the user should have all that start with `x2cad-`. The README has the command.

| Extra | Needed for | Size, about |
| --- | --- | --- |
| `preview` | The PNGs of `draw`, `sections render` and `to-img`, so for every drawing you inspect. Includes `dxf`. | 150 MB |
| `dxf` | `to-dxf` without previews | 100 MB |
| `bricks` | The `x2cad-bricks` skill | 50 MB |
| `photo` | The `x2cad-photo` and `x2cad-survey` skills. The first SAM trace also downloads the model, 184 MB. | 1 GB to 6 GB, depending on the OS |
| `cad` | Views of 3D models in `x2cad-drafting` | 600 MB |

- x2cad isn't on PyPI, so a package with that name there could belong to someone else. Warn the user if they try it.
- In a checkout of x2cad itself, run `uv sync --all-extras` instead.
