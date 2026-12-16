#!/bin/sh
# Run lucix from this skill's folder, from any directory: `lucix.sh denoise SOURCE... --task TASK`, the same
# arguments as the `lucix` command. Relative SOURCE paths stay relative to the caller's directory.
#
# Needs uv (https://docs.astral.sh/uv/): it fetches Python 3.13 and the packages in requirements.txt on the first
# run, keeps them in its cache and reuses them, so there is nothing else to install. The folder is found from this
# script's real location, so a symlinked or copied skill folder works.
here=$(cd "$(dirname "$(realpath "$0")")" && pwd)

command -v uv >/dev/null || { echo "lucix: needs uv, see https://docs.astral.sh/uv/getting-started/installation/" >&2; exit 1; }

unset VIRTUAL_ENV  # another project's active venv must not replace lucix's own
# PYTHONPATH makes `lucix` (the package next to this script) importable without installing it; -P keeps the
# caller's directory off sys.path, so a folder called lucix/ there can't shadow it.
PYTHONPATH="$here" exec uv run --quiet --no-project --python 3.13 \
    --with-requirements "$here/requirements.txt" python -P -m lucix "$@"
