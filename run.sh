#!/bin/sh
cd "$(dirname "$0")" || exit 1
REF="${1:-gles1}"
MAP="$2"
if [ ! -f cstrike/liblist.gam ] || [ ! -f valve/liblist.gam ]; then
  echo "Missing game files: put the valve and cstrike folders into $(pwd)" >&2
  exit 1
fi
export LD_LIBRARY_PATH="$PWD:$LD_LIBRARY_PATH"
export SDL_VIDEODRIVER=kmsdrm
export XASH3D_BASEDIR="$PWD"
if [ -n "$MAP" ]; then
  exec ./xash3d -ref "$REF" -game cstrike -width 640 -height 480 -fullscreen -log +sv_lan 1 +maxplayers 10 +map "$MAP"
fi
exec ./xash3d -ref "$REF" -game cstrike -width 640 -height 480 -fullscreen -log
