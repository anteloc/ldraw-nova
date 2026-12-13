#!/bin/sh
# Linux part of ./setup.sh (x86_64 or arm64): installs inside this checkout,
# tools in bin/, the LDraw library in data/ldraw, Python in .venv. Run ./setup.sh, not this.
# Also used by setup-win-wsl.sh (it sets LDRAW_SETUP_WSL=1).
# You install LeoCAD yourself (see docs/setup.md); this script only checks for it.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$root"
setup_name=setup-linux
platform_label="Linux"
leocad_candidates=""
leocad_help="Install it yourself, system-wide, so that \`leocad\` is on PATH: the AppImage or the package from
https://www.leocad.org/ (or export LEOCAD=/path/to/leocad)."
render_help="LeoCAD needs an X display (\$DISPLAY; Xvfb on a headless machine) and the system OpenGL and X
libraries: see \"Rendering on Linux and WSL2\" in docs/setup.md. Software OpenGL may help:
export LIBGL_ALWAYS_SOFTWARE=1. Then check again with ./setup.sh --check."
profile_hint="~/.bashrc and ~/.profile (bash) or ~/.zshenv (zsh)"
if [ -n "${LDRAW_SETUP_WSL:-}" ]; then
  setup_name=setup-win-wsl
  platform_label="Windows (WSL2)"
  leocad_help="Install the Linux version of LeoCAD inside this WSL2 distribution, system-wide, so that
\`leocad\` is on PATH (the AppImage or the package from https://www.leocad.org/; WSLg shows its
window). A LeoCAD for Windows is handy to open the generated models from Windows, but nova's
renders run Linux LeoCAD inside WSL2: they pass it Linux paths."
  render_help="In WSL2, LeoCAD renders through WSLg: \`echo \$DISPLAY\` should print :0 (if it does not, run
wsl --update, then wsl --shutdown, in PowerShell). It also needs the system OpenGL and X libraries:
see \"Rendering on Linux and WSL2\" in docs/setup.md. Software OpenGL may help:
export LIBGL_ALWAYS_SOFTWARE=1. Then check again with ./setup.sh --check."
  profile_hint="~/.bashrc and ~/.profile (bash) or ~/.zshenv (zsh); start VS Code from this
     terminal with \`code .\`"
fi
. "$root/scripts/setup-lib.sh"
parse_options "$@"

step "Checks"
[ "$(uname -s)" = Linux ] || die "this script is for Linux; run ./setup.sh, which picks the right one"
case "$(uname -m)" in x86_64 | aarch64 | arm64) ;; *) die "unsupported processor $(uname -m)" ;; esac
need_tools curl tar unzip
if [ -z "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ]; then
  warn "no display found. LeoCAD needs one to render: on a headless machine start a virtual one
  first (Xvfb :99 -screen 0 1920x1080x24 & export DISPLAY=:99)."
fi

confirm_and_install
