# Nine-point induced density, incomplete grids, and the grid exterior

* [Nine-point density and the square patch](dense-nine.md) proves that 17 induced edges on nine vertices are impossible. An uncompleted eight-point rook patch forces six witnesses with exactly one edge and an independent 13-set with fixed pair incidences.
* [The grid exterior](grid-exterior.md) gives an exact ninety-vertex construction target and the corresponding order bound for 13-regular spectral-band graphs.
* [Earlier support lemma](support_lemma.md) is included from the preceding round. The stated results concern strongly regular (99,14,1,2) graphs if they exist.

Run with Python 3.10 or newer:

    python3 dense9.py
    python3 check.py
    python3 components.py
    python3 profiles.py

The 17-edge impossibility has a mathematical proof. Its independent 810-case check uses only the standard library. The one-edge theorem for the six witnesses is combinatorial; it does not depend on a solver. The positive control reconstructs an actual rook graph from its six-vertex prism exterior.

## Sixteen edges

Exactly twelve isomorphism types on nine vertices and sixteen edges satisfy the necessary pair cap. No such nine-set can have maximum degree at least six. At a vertex of degree d, its neighborhood induces at most floor(d/2) edges, and each of the 8−d nonneighbors has at most two neighbors in that neighborhood. This bounds the total by d+floor(d/2)+2(8−d)+binom(8−d,2), which is below sixteen for d=6,7,8. The optional enumerate16.py uses the NetworkX atlas of all seven-vertex graphs as a starting set, exhaustively adds two vertices, and uses exact isomorphism checks. The file 16.txt gives the twelve graph6 strings, and layers16.py exhausts their possible multisets of external neighborhoods against the nine anchors. It respects the pair equations and the exclusion of a seventeen-edge set after a single vertex replacement. All twelve types survive these constraints, with 65 distinct labeled first-neighborhood profiles altogether. None is certified to extend by this calculation.

    python3 enumerate16.py
    python3 layers16.py

Only enumerate16.py needs NetworkX. NineArithmetic.lean formalizes three terminal lemmas: the sign-count split, the three-row disjointness argument, and the witness edge-count arithmetic. All three compiled against mathlib and use only the standard axioms propext, Classical.choice, and Quot.sound. The graph-theoretic deductions and spectral reconstruction are written mathematical proofs.
