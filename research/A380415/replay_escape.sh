#!/bin/sh
set -eu
# Work in research/A380415 under its pinned Lean 4.33.1 / Mathlib environment.
export LEAN_PATH=".:${LEAN_PATH:-}"
for mod in CrossingWindow CrossingDensity LastCrossing CrossingSparsity DyadicEscape EscapeBridge; do
    lean -o "$mod.olean" "$mod.lean"
done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 high_window.cpp -o "$tmp/set"
c++ -O3 -std=c++17 replay_high_window.cpp -o "$tmp/seeds"
for b in 400 800 1600; do "$tmp/set" "$b" fifth; done > high-window.log
for b in 400 800 1600; do "$tmp/set" "$b" dyadic; done > dyadic-high.log
for b in 400 800 1600; do "$tmp/seeds" "$b" fifth; done > high-window-replay.log
for b in 400 800 1600; do "$tmp/seeds" "$b" dyadic; done > dyadic-high-replay.log
python3 find_crossing.py > crossing-witnesses.log
python3 check_crossing.py
c++ -O3 -std=c++17 all.cpp -o "$tmp/base"
"$tmp/base" > crossing-base-forward.log
python3 exact_image.py > crossing-base-image.log
lean -j 1 --run ClosureChecker.lean EscapeBridge A380415Crossing.finite_aperture
lean -j 1 --run ClosureChecker.lean DyadicEscape A380415Crossing.dyadic_sparsity
lean -j 1 --run ClosureChecker.lean CrossingSparsity A380415Crossing.sparsity
lean -j 1 --run ClosureChecker.lean DyadicEscape A380415Crossing.parent_from_dips
