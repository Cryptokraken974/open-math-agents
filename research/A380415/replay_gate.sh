#!/bin/sh
set -eu
export LEAN_PATH=".:${LEAN_PATH:-}"
python3 generate_gate.py
python3 generate_gap.py
for mod in GateCore Gap3 Gap9 ExtremalGate SharpGate IntervalBarrier ResidueBarrier; do
    lean -o "$mod.olean" "$mod.lean"
done
python3 verify_gate.py
python3 residue_paths.py
lean -j 1 --run ClosureChecker.lean ExtremalGate Gate415.parent_iff
lean -j 1 --run ClosureChecker.lean SharpGate Gate415.sharp3
lean -j 1 --run ClosureChecker.lean IntervalBarrier A380415Interval.impossible
lean -j 1 --run ClosureChecker.lean ResidueBarrier A380415Residue.finite_path
python3 prime_image_path.py > prime-image-path.log
python3 verify_prime_image.py
