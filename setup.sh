#!/bin/sh
# Set up ldraw-nova: the one command to run, on macOS, Linux, or Windows inside WSL2.
# It runs the matching scripts/setup-<platform>.sh. Options (--yes, --check) are passed on.
# See docs/setup.md.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
case "$(uname -s)" in
  Darwin) exec "$root/scripts/setup-macos.sh" "$@" ;;
  Linux)
    # WSL kernels report ...-microsoft-standard-WSL2 (WSL1: ...-Microsoft).
    if grep -qi microsoft "${LDRAW_SETUP_OSRELEASE:-/proc/sys/kernel/osrelease}" 2>/dev/null; then
      exec "$root/scripts/setup-win-wsl.sh" "$@"
    fi
    exec "$root/scripts/setup-linux.sh" "$@"
    ;;
  *)
    echo "setup: unsupported system $(uname -s). Use macOS, Linux, or Windows through WSL2 (see docs/setup.md)." >&2
    exit 2
    ;;
esac
