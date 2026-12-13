#!/bin/sh
# Windows part of ./setup.sh, inside WSL2 (Ubuntu): WSL-specific checks, then the Linux setup.
# Run ./setup.sh, not this; its options (--yes, --check) are passed on to setup-linux.sh.
# Run it in the Ubuntu terminal, from a clone in your Linux home (not /mnt/c).
# You install LeoCAD yourself (see docs/setup.md); the setup only checks for it.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
die() { printf 'setup-win-wsl: %s\n' "$*" >&2; exit 2; }

# --- 1. WSL2? (WSL1 reports "...-Microsoft", WSL2 "...-microsoft-standard-WSL2") -------
grep -q WSL2 "${LDRAW_SETUP_OSRELEASE:-/proc/sys/kernel/osrelease}" 2>/dev/null || die "run this inside WSL2.
In PowerShell, once:  wsl --install -d Ubuntu-24.04
(or convert an existing distribution: wsl --set-version <name> 2), then open the Ubuntu
terminal, clone the project into your Linux home and re-run."

# --- 2. In the Linux file system? ------------------------------------------------
# Windows drives (/mnt/c, ...) are slow from WSL and lose Linux file permissions.
case "$root" in
  /mnt/*) die "this clone is on a Windows drive ($root).
Clone it into your Linux home instead, e.g.
    git clone https://github.com/anteloc/ldraw-nova.git ~/ldraw-nova
then run ~/ldraw-nova/setup.sh." ;;
esac

# --- 3. WSLg display (LeoCAD needs one to render) ----------------------------------
[ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ] ||
  echo "warning: no WSLg display; update WSL (wsl --update in PowerShell) and restart it (wsl --shutdown) so LeoCAD can render" >&2

# --- 4. The Linux setup ------------------------------------------------------------
LDRAW_SETUP_WSL=1 exec "$root/scripts/setup-linux.sh" "$@"
