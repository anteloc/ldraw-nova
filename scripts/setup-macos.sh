#!/bin/sh
# macOS part of ./setup.sh (Apple silicon or Intel): installs inside this checkout,
# tools in bin/, the LDraw library in data/ldraw, Python in .venv. Run ./setup.sh, not this.
# You install LeoCAD yourself (see docs/setup.md); this script only checks for it.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$root"
setup_name=setup-macos
platform_label="macOS"
# LDRAW_SETUP_APPLICATIONS only exists so tests can use a folder other than /Applications.
leocad_candidates="${LDRAW_SETUP_APPLICATIONS:-/Applications}/LeoCAD.app/Contents/MacOS/LeoCAD"
leocad_help="Install it yourself: download LeoCAD from https://www.leocad.org/, open the .dmg and drag
LeoCAD.app to /Applications (or put \`leocad\` on PATH, or export LEOCAD=/path/to/LeoCAD)."
render_help="If LeoCAD was just installed, open it once from /Applications so that macOS lets it run,
then check again with ./setup.sh --check."
profile_hint="~/.zshrc (or ~/.zshenv)"
. "$root/scripts/setup-lib.sh"
parse_options "$@"

step "Checks"
[ "$(uname -s)" = Darwin ] || die "this script is for macOS; run ./setup.sh, which picks the right one"
case "$(uname -m)" in arm64 | x86_64) ;; *) die "unsupported processor $(uname -m)" ;; esac
need_tools curl tar unzip

confirm_and_install
