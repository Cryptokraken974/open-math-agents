#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LEAN_PATH="$PWD:$(cat /tmp/kap-pinned/path)"
exec /workspace/kap33/lean-4.33.1-linux/bin/lean -j1 -o "$1.olean" "$1.lean"
