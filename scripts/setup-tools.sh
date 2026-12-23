#!/bin/sh
# Project-local tool installation, matching ldraw-mecha's uv layout.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$root"
UV_VERSION=0.9.3
LDRAW_XRAY_VERSION=0.5.0
JEV_RERANK_VERSION=0.5.0
LDRAW_ANNOTATOR_VERSION=0.5.0
LSYNTH_NOVA_VERSION=0.5.0
LDRAW_MUJOCO_VERSION=0.5.0
X2CAD_VERSION=f7e6477add6c5842f2d454057cab90aba81c2508 # a commit: x2cad has no releases yet
BUN_VERSION=1.4.4
MPD2GLB_VERSION=0.9.1
export UV_CACHE_DIR="$root/.cache/uv"
export UV_PYTHON_INSTALL_DIR="$root/bin/python"
export UV_PYTHON_PREFERENCE=only-managed
export UV_TOOL_DIR="$root/bin/uv-tools"
export UV_TOOL_BIN_DIR="$root/bin"
for tool in curl tar unzip; do
  command -v "$tool" >/dev/null 2>&1 || { echo "Install $tool, then rerun ./setup.sh" >&2; exit 2; }
done
case "$(uname -s)-$(uname -m)" in
  Darwin-arm64) platform=aarch64-apple-darwin; bun_platform=darwin-aarch64 ;;
  Darwin-x86_64) platform=x86_64-apple-darwin; bun_platform=darwin-x64 ;;
  Linux-x86_64) platform=x86_64-unknown-linux-gnu; bun_platform=linux-x64 ;;
  Linux-aarch64) platform=aarch64-unknown-linux-gnu; bun_platform=linux-aarch64 ;;
  *) echo 'Supported systems: macOS or Linux (including WSL), arm64 or x86_64.' >&2; exit 2 ;;
esac
printf 'Installing uv %s and xray/jev-rerank/annotator/lsynth/mujoco/x2cad %s/%s/%s/%s/%s/%.7s, bun %s and mpd2glb %s under %s/bin\n' "$UV_VERSION" "$LDRAW_XRAY_VERSION" "$JEV_RERANK_VERSION" "$LDRAW_ANNOTATOR_VERSION" "$LSYNTH_NOVA_VERSION" "$LDRAW_MUJOCO_VERSION" "$X2CAD_VERSION" "$BUN_VERSION" "$MPD2GLB_VERSION" "$root"
printf 'Official LDraw library: %s/data/ldraw (existing complete library is reused)\n' "$root"
mkdir -p bin .cache data
tmp=$(mktemp -d "$root/.cache/setup.XXXXXX")
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
fetch() { curl --fail --location --retry 3 --output "$2" "$1"; }
case "$(bin/uv --version 2>/dev/null || true)" in
  "uv $UV_VERSION "* | "uv $UV_VERSION") ;;
  *)
    fetch "https://github.com/astral-sh/uv/releases/download/$UV_VERSION/uv-$platform.tar.gz" "$tmp/uv.tar.gz"
    tar -xzf "$tmp/uv.tar.gz" --strip-components=1 -C bin
    ;;
esac
bin/uv tool install --python 3.13 --reinstall "https://github.com/anteloc/ldraw-xray/releases/download/v$LDRAW_XRAY_VERSION/ldraw_xray-$LDRAW_XRAY_VERSION-py3-none-any.whl"
bin/uv tool install --python 3.13 --reinstall "https://github.com/anteloc/jev-rerank/releases/download/v$JEV_RERANK_VERSION/jev_rerank-$JEV_RERANK_VERSION-py3-none-any.whl"
bin/uv tool install --python 3.13 --reinstall "https://github.com/anteloc/ldraw-annotator-nova/releases/download/v$LDRAW_ANNOTATOR_VERSION/ldraw_annotator_nova-$LDRAW_ANNOTATOR_VERSION-py3-none-any.whl"
bin/uv tool install --python 3.13 --reinstall "https://github.com/anteloc/lsynth-nova/releases/download/v$LSYNTH_NOVA_VERSION/lsynth_nova-$LSYNTH_NOVA_VERSION-py3-none-any.whl"
bin/uv tool install --python 3.13 --reinstall "https://github.com/anteloc/ldraw-mujoco/releases/download/v$LDRAW_MUJOCO_VERSION/ldraw_mujoco-$LDRAW_MUJOCO_VERSION-py3-none-any.whl"
bin/uv tool install --python 3.13 --reinstall "x2cad[preview,bricks] @ https://github.com/anteloc/x2cad/archive/$X2CAD_VERSION.tar.gz"
# GLB export: bun runs the single-file mpd2glb bundle; scripts/mpd2glb.sh uses only these two.
if [ "$(bin/bun --version 2>/dev/null || true)" != "$BUN_VERSION" ]; then
  fetch "https://github.com/oven-sh/bun/releases/download/bun-v$BUN_VERSION/bun-$bun_platform.zip" "$tmp/bun.zip"
  unzip -q -o -j "$tmp/bun.zip" '*/bun' -d bin
  chmod +x bin/bun
fi
if [ "$(cat bin/.mpd2glb-version 2>/dev/null || true)" != "$MPD2GLB_VERSION" ] || [ ! -f bin/mpd2glb.mjs ]; then
  fetch "https://github.com/anteloc/mpd2glb/releases/download/v$MPD2GLB_VERSION/mpd2glb-$MPD2GLB_VERSION.zip" "$tmp/mpd2glb.zip"
  unzip -q -o -j "$tmp/mpd2glb.zip" '*/mpd2glb.mjs' -d bin
  printf '%s\n' "$MPD2GLB_VERSION" > bin/.mpd2glb-version
fi
if [ ! -f data/ldraw/LDConfig.ldr ] || [ ! -d data/ldraw/parts ] || [ ! -d data/ldraw/p ]; then
  if [ -e data/ldraw ]; then
    echo 'data/ldraw is incomplete; move it aside and rerun setup.' >&2
    exit 2
  fi
  fetch https://library.ldraw.org/library/updates/complete.zip "$tmp/complete.zip"
  unzip -q "$tmp/complete.zip" -d "$tmp/library"
  test -f "$tmp/library/ldraw/LDConfig.ldr"
  test -d "$tmp/library/ldraw/parts"
  test -d "$tmp/library/ldraw/p"
  mv "$tmp/library/ldraw" data/ldraw
fi
