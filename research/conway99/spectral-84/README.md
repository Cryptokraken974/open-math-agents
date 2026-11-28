# Conway 99-graph research: recovering the graph from 84 vertices

Research note for Conway99Graph.conway99Graph, Cryptokraken974, 28 November 2026. The existence question remains open. All graph calculations below use integers or are accompanied by exact checks.

## Two equivalent construction targets

- **Unlabeled spectral target.** Construct any simple graph with characteristic polynomial (t−12)(t−3)^40 t^7 (t+2)^6 (t+4)^30. Its 84 vertices determine all 15 missing vertices of a rooted Conway graph. The necessary spectrum was published by Natal and Al-saadi. The inverse proof uses the classification of connected graphs with smallest eigenvalue at least −2. See [the converse proof](spectral_proof.md).
- **Labeled packing target.** Use the 84 unordered nonmate pairs of 14 labels as vertices. Find 504 edges such that codegree(x,y) + adjacency(x,y) + |x∩y| ≤ 2 for each distinct pair. An integral matrix argument proves that all mixed constraints follow. A 503-edge universal upper bound would refute Conway's existence conjecture. See [the proof](outer_packing_proof.md).

Check an 84-vertex candidate with python3 spectral_reconstruction.py candidate.json --output completion.json. Without arguments the program reconstructs the hidden labels and all 23 missing vertices from three independently shuffled exteriors of the known 243-vertex graph. It checks all pairs and rejects a one-edge perturbation.

## Concrete searches

| Target | Verified example | Limitation of this example |
| --- | ---: | --- |
| 99-vertex packing, target 690 edges | 615 edges | All 4,236 missing edges are individually forbidden. Admitting even one new edge costs at least three deletions. |
| Labeled 84-vertex packing, target 504 edges | 420 edges | This example is 10-regular and inclusion-maximal. Its edges cannot be improved by changing all edges incident to any chosen one or two exterior vertices (exact finite checks). |
| 99 vertices induced from a strongly regular (243,22,1,2) graph | 558 edges | A spectral integer inequality proves this is the maximum over all subsets of all such hosts. The ternary host attains it. |

Reproduce the finite checks:

    python3 check_packings.py 99 examples/packing-615.json
    python3 examples/rebuild_615.py examples/packing-615.json
    python3 examples/check_615_deletions.py examples/packing-615.json
    python3 check_packings.py 84 examples/outer-420.json
    python3 examples/check_420_stars.py examples/outer-420.json
    python3 examples/check_420_two_stars.py examples/outer-420.json
    python3 examples/check_420_distance.py examples/outer-420.json
    python3 rooted_control.py
    python3 spectral_reconstruction.py

The 420-edge example obeys the outer inequalities. Adjoining the prescribed 15 vertices and 189 edges gives examples/rooted-609.json, which satisfies every one of the 4,851 original pair bounds. Both examples are inclusion-maximal. For the 420-edge example, every solution on the same outer labels must delete at least 38 existing edges and add at least 122. The four missing incidences at any untouched vertex determine its options for the two new neighbors. There are 168 possible completed neighborhoods. Two untouched vertices must agree on their edge and exact common-neighbor count. Two independent maximum-clique enumerations find that at most eight of the 84 vertices can retain all their old neighbors. Each deleted edge touches only two vertices.

## Further results

- [Degree bounds](degree/degree_certificate_proof.md) give maximum degree at most 14 for packings with 687 or more edges. At and above 690 this follows from a Lean-checked inequality. The three lower edge counts use 250 exact rational infeasibility certificates.
- [Triangle reconstruction](triangle/reconstruction.md) gives a separate 60-vertex search and describes which outer incidence data uniquely determine the 36 unknown near vertices' adjacencies. The [far-graph obstruction](triangle/far_spectrum.md) excludes all Cayley graphs on the 60 far vertices, including when that symmetry need not extend to the full graph. A further [96-vertex spectral criterion](triangle/deleted_triangle_spectrum.md) uses deletion of the triangle itself. 
- [Translation-invariant starting graphs](cores/result.md) exclude five full undirected translation directions in any cyclic or abelian labeling, even allowing the completion to break all translation symmetry.
- [Ternary host bound](ternary/bound.md) gives the 558-edge inequality and a sharp example.

## Formal scope

The Lean files in lean/ prove the dense-degree bound, saturation of the 84-by-84 matrix under the outer packing inequalities, rigidity of the rational quotient under its matrix hypotheses, and the integral matrix moment lemma. The spectral reconstruction and graph equivalences have written mathematical proofs. The computer controls test finite examples. None asserts that the required 84-vertex graph exists.
