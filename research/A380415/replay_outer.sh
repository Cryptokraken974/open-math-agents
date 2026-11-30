#!/bin/sh
# Run inside the pinned Lean environment with H1 and its reduction imports built.
set -eu
cd "$(dirname "$0")"
export LEAN_PATH=".:${LEAN_PATH:-}"
python3 build_image.py
python3 split_image.py
python3 finish_image.py
for mod in ImageCore ImageBridge SearchTree; do
  lean -j 1 -o "$mod.olean" "$mod.lean"
done
while IFS= read -r mod; do
  lean -j 1 -o "$mod.olean" "$mod.lean"
done <image-modules.txt
lean -o Certified374.olean Certified374.lean
lean --run ClosureChecker.lean Certified374 A380415Image.reduce374
