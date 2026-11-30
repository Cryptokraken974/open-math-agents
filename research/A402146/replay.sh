#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LEAN_PATH="$PWD:${LEAN_PATH:-}"
for mod in RestrictedGrowth A402146Consecutive A402146Shapes A402146General A402146PrimeIndex A402146DivisorCount A402146Integer; do
  lean -j1 -o "$mod.olean" "$mod.lean"
done
lean --run ClosureChecker.lean A402146Integer A402146.oddDivisor_identity
