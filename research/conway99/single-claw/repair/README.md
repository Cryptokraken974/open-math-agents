# Exact repair distance for the 210-failure graph

The graph in ../constructions/partial-84.txt has 504 edges. Exactly **55 of its edges must be removed** to obtain a spanning subgraph in which every distinct pair has adjacency indicator plus common-neighbor count at most two. The 55 edges in drop.json suffice. That particular 449-edge subgraph is maximal: none of its missing edges can be added while preserving the upper bound.

Consequently any genuine 12-regular exterior, on any labeling, differs from this candidate by at least 55 deletions and 55 insertions. Indeed the intersection of the two graphs already satisfies the upper bound, since both adjacency and common-neighbor counts are monotone under taking subgraphs. The listed deletions solve the upper-bound relaxation only. The resulting degree sequence and 187 uncovered pairs disqualify this example from the original problem.

## Combinatorial encoding and checks

For every unordered pair x,y list its routes of length one or two in the candidate. A surviving direct edge counts as one route and each surviving common neighbor gives one more. For each triple of different routes, the union of their edges must contain a deletion. Conversely, hitting all these triples leaves at most two routes per pair. This gives 273 positive clauses. There are 49 clauses with pairwise disjoint edge sets as certified by dual.json. Any solution must spend at least one deletion on each of those 49 groups.

The Boolean formula uses one variable for each original edge, true for deletion. In each of the 49 disjoint groups a forward totalizer records deletions in excess of the first. Ungrouped variables are counted directly. A second totalizer allows at most five excess deletions overall, encoding a limit of 54. The group totalizers saturate at seven; a satisfying assignment cannot reach that value because it would already exceed the global budget. The totalizers only need forward implications. Given actual deletions the auxiliary variables can always be chosen to be the true unary counts.

The generated instance has 2,791 variables and 7,266 clauses. CaDiCaL 2.1.2 returned UNSAT and generated an LRAT certificate. Both the reference lrat-check and the included independent checker validated the empty clause. The proof for this case uses only ordered reverse-unit-propagation additions and deletions. The certificate can be regenerated locally to avoid distributing a 142 MiB text proof.

From this directory, with Python 3.10+, C++17 and CaDiCaL 2.1.2:

    python3 verify.py
    python3 completion.py
    python3 sat.py ../constructions/partial-84.txt dual.json 54 /tmp/conway-repair.cnf
    cadical --lrat --no-binary /tmp/conway-repair.cnf /tmp/conway-repair.lrat
    c++ -O2 -std=c++17 check_rup.cpp -o /tmp/conway-check-rup
    /tmp/conway-check-rup /tmp/conway-repair.cnf /tmp/conway-repair.lrat

The expected CaDiCaL return code is 20. Replayed certificate: 289,600 learned clauses, including the empty clause. The SHA-256 of the generated CNF is 1a37a5cda328a77bdf1a5228d2601fca0e747b51094484d053f25f7ba76d6e1e. The LRAT text produced in this run has SHA-256 d25417f63c196339da0a4ec67546d43dfd703aa4b2857862786f7538f37d9782. A different valid derivation may have a different digest.

## Local moves

Every valid simple degree-preserving two-edge switch of the 210-failure graph increases the number of failed pairs. There are 184,254 distinct such switches and the smallest increase is five. The histogram is in switch.log. Replay the exhaustive part alone with:

    c++ -O3 -std=c++17 switch.cpp -o /tmp/conway-switch
    /tmp/conway-switch ../constructions/partial-84.txt /tmp/conway-switch-result.txt 0

The certificates apply to this one candidate. They impose no positive lower bound on the minimum number of failed pairs over all 84-vertex graphs.
