#!/bin/sh
set -eu
# Run from research/A380415 under the pinned Lean/Mathlib environment.
# H1.olean, Global.olean and Horizon.olean must already be on LEAN_PATH.
export LEAN_PATH=".:${LEAN_PATH:-}"
compile() { lean -o "$1.olean" "$1.lean"; }
compile RatioMerge
compile SharedCut
compile SharedCore
compile ExactBand
python3 generate_shared.py > shared-mods.txt
while read -r module; do compile "$module"; done < shared-mods.txt
compile SharedResult
lean -j 1 --run ClosureChecker.lean SharedResult A380415Shared.finite_stable
lean -j 1 --run ClosureChecker.lean SharedResult A380415Shared.cut32_values
lean -j 1 --run ClosureChecker.lean SharedCut A380415Shared.dyadic
compile MergerDelay
compile MergerBudget
lean -j 1 --run ClosureChecker.lean MergerDelay A380415Shared.prime_run_separates
lean -j 1 --run ClosureChecker.lean MergerBudget A380415Shared.loss_iff
