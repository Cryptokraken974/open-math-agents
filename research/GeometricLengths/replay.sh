#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LEAN_PATH="$PWD:${LEAN_PATH:-}"
for m in PriorLift Geometric Complement Dyadic Classification; do
  lean -j1 -o "$m.olean" "$m.lean"
done
lean --run ClosureChecker.lean Classification CentralDyadic.classification
