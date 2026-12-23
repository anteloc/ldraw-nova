# Sourced (not run) by scripts/setup-macos.sh, setup-linux.sh and setup-win-wsl.sh, which ./setup.sh runs.
# The caller sets $root, $setup_name, $platform_label, $leocad_candidates, $leocad_help,
# $render_help and $profile_hint, then calls parse_options, its own checks and confirm_and_install.
yes=0
check_only=0

setup_usage() {
  cat <<EOT
Usage: ./setup.sh [--yes] [--check]
  --yes    answer yes to every question (unattended runs)
  --check  run the checks and show what would be installed, without changing anything
EOT
}

parse_options() {
  for arg in "$@"; do
    case "$arg" in
      -y | --yes) yes=1 ;;
      --check) check_only=1 ;;
      -h | --help) setup_usage; exit 0 ;;
      *) setup_usage >&2; exit 2 ;;
    esac
  done
}

step() { printf '\n==> %s\n' "$*"; }
have() { command -v "$1" >/dev/null 2>&1; }
die() { printf '%s: %s\n' "$setup_name" "$*" >&2; exit 2; }
warn() { printf 'warning: %s\n' "$*" >&2; }

# ask QUESTION DEFAULT(y|n): status 0 means yes. --yes answers yes; with no terminal it stops.
ask() {
  if [ "$yes" = 1 ]; then printf '%s (--yes: yes)\n' "$1"; return 0; fi
  [ -t 0 ] || die "no terminal to ask: $1
Run it from a terminal, or re-run with --yes to answer yes to every question."
  if [ "$2" = y ]; then hint='[Y/n]'; else hint='[y/N]'; fi
  printf '%s %s ' "$1" "$hint"
  read -r answer || answer=
  case "$answer" in
    [yY] | [yY][eE][sS]) return 0 ;;
    [nN] | [nN][oO]) return 1 ;;
    "") [ "$2" = y ] ;;
    *) return 1 ;;
  esac
}

# ver NAME: the version pinned in scripts/setup-tools.sh (NAME is e.g. LDRAW_XRAY_VERSION).
ver() { sed -n "s/^$1=//p" "$root/scripts/setup-tools.sh"; }

# need_tools TOOL...: the downloads need these; on Debian/Ubuntu offer to install what is missing.
need_tools() {
  missing=
  for t in "$@"; do have "$t" || missing="$missing $t"; done
  [ -n "$missing" ] || { echo "ok: $*"; return 0; }
  if have apt-get && have sudo; then
    cmd="sudo apt-get update && sudo apt-get install -y ca-certificates$missing"
    echo "Missing:$missing"
    if [ "$check_only" = 1 ]; then die "missing:$missing (install with: $cmd)"; fi
    if [ "$yes" = 1 ] && ! sudo -n true 2>/dev/null; then
      die "missing:$missing, and sudo needs a password, so --yes cannot install them. Run:
    $cmd"
    fi
    if ask "Install$missing now with sudo apt-get?" n; then
      sudo apt-get update && sudo apt-get install -y ca-certificates$missing
      return 0
    fi
    die "missing:$missing. Install them (for example: $cmd) and re-run."
  fi
  die "missing:$missing. Install them with your package manager and re-run."
}

# find_leocad: print the LeoCAD nova will use, in the order the code uses
# (LEOCAD, then leocad on PATH, then the platform's candidates); status 1 when there is none.
find_leocad() {
  if [ -n "${LEOCAD:-}" ] && { [ -x "$LEOCAD" ] || have "$LEOCAD"; }; then printf '%s\n' "$LEOCAD"; return 0; fi
  if found=$(command -v leocad 2>/dev/null); then printf '%s\n' "$found"; return 0; fi
  for candidate in $leocad_candidates; do
    if [ -x "$candidate" ]; then printf '%s\n' "$candidate"; return 0; fi
  done
  return 1
}

# leocad_render_check LEOCAD: render one brick through nova's own renderer (./ldraw-agent cad-check,
# the code review uses), so a missing display or library shows up now, not at the first review.
# Needs the installed tools and parts library; before that it is skipped. Status 1 when it fails.
leocad_render_check() {
  if [ ! -d "$root/data/ldraw/parts" ] || [ ! -x "$root/.venv/bin/python" ]; then
    echo "LeoCAD test render: skipped until setup has installed the tools and the parts library."
    return 0
  fi
  check_dir="$root/.cache/setup-render-check"
  rm -rf "$check_dir"
  mkdir -p "$check_dir"
  printf '0 Setup render check\r\n0 Name: setup-render-check.ldr\r\n1 4 0 0 0 1 0 0 0 1 0 0 0 1 3001.dat\r\n' \
    > "$check_dir/setup-render-check.ldr"
  printf 'LeoCAD test render (one brick, as review renders): '
  render_status=0
  report=$(LEOCAD="$1" "$root/ldraw-agent" --library "$root/data/ldraw" cad-check \
    "$check_dir/setup-render-check.ldr" --timeout 120 2>&1) || render_status=$?
  rm -rf "$check_dir"
  case "$render_status:$report" in
    0:*'"checks_passed": true'*) echo ok; return 0 ;;
  esac
  echo FAILED
  printf '%s\n' "$report" | sed -n '1,6s/^/  /p'
  printf '%s\n' "$render_help"
  return 1
}

row() { printf '  %-28s %s\n' "$1" "$2"; }

confirm_and_install() {
  cat <<EOT

This will set up ldraw-nova's tools for $platform_label, all inside
  $root

EOT
  row "uv $(ver UV_VERSION)" "bin/uv, bin/uvx"
  row "Python environment" ".venv (Python 3.13, downloaded by uv into bin/python)"
  row "ldraw-xray $(ver LDRAW_XRAY_VERSION)" "bin/ldraw-xray"
  row "jev-rerank $(ver JEV_RERANK_VERSION)" "bin/jev-rerank"
  row "ldraw-annotator $(ver LDRAW_ANNOTATOR_VERSION)" "bin/ldraw-annotator"
  row "lsynth-nova $(ver LSYNTH_NOVA_VERSION)" "bin/lsynth"
  row "ldraw-mujoco $(ver LDRAW_MUJOCO_VERSION)" "bin/ldraw-mujoco"
  row "x2cad $(ver X2CAD_VERSION | cut -c1-7)" "bin/x2cad"
  row "bun $(ver BUN_VERSION), mpd2glb $(ver MPD2GLB_VERSION)" "bin/bun, bin/mpd2glb.mjs (GLB export)"
  row "Model selector viewer" "bin/ldbi-viewer/"
  row "LDraw parts library" "data/ldraw (current complete.zip)"
  cat <<EOT

About 1.7 GB in total. Nothing is installed anywhere else: no sudo, no package
manager, and your shell profile is not edited. Items already at these versions
are skipped. LeoCAD is not part of this: you install it yourself.

EOT
  if leocad=$(find_leocad); then
    echo "LeoCAD: $leocad (your own installation)"
  else
    leocad=
    printf 'LeoCAD: not found.\n%s\n' "$leocad_help"
    if [ "$check_only" != 1 ]; then
      echo
      ask "Continue without LeoCAD? Rendering (review previews, xray boards) will not work until it is installed." n ||
        { echo "Cancelled: nothing was installed. Install LeoCAD and re-run ./setup.sh."; exit 1; }
    fi
  fi
  if [ "$check_only" = 1 ]; then
    check_status=0
    if [ -n "$leocad" ]; then leocad_render_check "$leocad" || check_status=1; fi
    echo
    echo "--check: nothing was changed."
    exit "$check_status"
  fi
  echo
  ask "Install the tools listed above into this checkout?" n || { echo "Cancelled: nothing was installed."; exit 1; }
  "$root/scripts/setup-core.sh"
  echo
  if [ -n "$leocad" ] && ! leocad_render_check "$leocad"; then
    cat <<EOT

The tools are installed, but LeoCAD could not render (see above): review previews and xray
boards fail until that is fixed. Then check it again, without reinstalling: ./setup.sh --check
Also add the export lines printed above to $profile_hint.
EOT
    exit 1
  fi
  cat <<EOT

Setup finished. Next:
  1. add the export lines printed above (LDRAW_DIR, LDRAWDIR, ...) to $profile_hint;
  2. open a new terminal, and restart your editor and agents (Claude Code, Codex)
     from it, so they see the new variables.
See docs/setup.md. LeoCAD stays your own installation: it also opens the generated models.
EOT
}
