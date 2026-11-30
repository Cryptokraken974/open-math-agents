Read Proof.md for the matrix argument and citations. Columns.lean defines the exact seven-way row recursion with remaining column capacities. Its two theorems are about this recursion. The identification with matrices by deleting the first row is given in the written proof and the row cases in the source. A zero-capacity third column gives the two-column problem.
With Lean 4.33.1 and mathlib 0df444a360eaa60ab8c11dca51a86af692955474 on the Lean path:
```sh
lean -o Columns.olean Columns.lean
export LEAN_PATH=".:$LEAN_PATH"
lean --run ClosureChecker.lean Columns MatrixCount.twoColumns
lean --run ClosureChecker.lean Columns MatrixCount.threeColumns
python3 check.py
```
build.py optionally regenerates Columns.lean using SymPy. Interpolation proposes polynomials only. Lean proves them for all n by induction without trusting the generator.
