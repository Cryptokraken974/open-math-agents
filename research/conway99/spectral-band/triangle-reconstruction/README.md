# Rooted triangle reconstruction and distance between Conway completions

- [Distance gap](distance_gap.md) proves that two different labeled Conway graphs whose edge sets differ by at most 30 deletions are related by a single transposition and differ by exactly 24 deletions. A graph with at least 670 edges has at most one completion. A graph with at least 663 edges has at most two.
- [Eigenfunction support and switching](support_rigidity.md) proves a lower bound of 14 for the support of a −4 eigenfunction, identifies the equality case, and supplies the support lemma used in the distance proof.
- [Exterior triangle reconstruction](triangle_scaffold.md) gives the formula reconstructing the entire graph from its 140 labeled exterior triangles, the 273 independent parity checks, and the uniqueness result for three erased triangles.
- [Recorded output](checks.txt) gives results of the exact finite checks. The graph equivalences and distance theorem are written mathematical proofs.

Run the full verification with Python 3.10 or newer and a C++17 compiler.

    python3 replay.py

The C++ executable is built in a temporary directory. The controls use no network or additional Python packages. Individual Python scripts can also be run directly. Use python3 triangle_scaffold.py candidate.json to test a list of 137–140 labeled exterior triangles, where each triangle consists of three pairs of distinct labels from 0 to 13 and the mate of i is i XOR 1.
