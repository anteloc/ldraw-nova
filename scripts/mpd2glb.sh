#!/bin/sh
# Run the project-local mpd2glb bundle with the project-local bun. ./setup.sh installs both.
set -eu
bin=$(CDPATH= cd -- "$(dirname -- "$0")/../bin" && pwd)
[ -f "$bin/mpd2glb.mjs" ] && [ -x "$bin/bun" ] || { echo "mpd2glb: bin/mpd2glb.mjs or bin/bun is missing; run ./setup.sh" >&2; exit 2; }
exec "$bin/bun" "$bin/mpd2glb.mjs" "$@"
