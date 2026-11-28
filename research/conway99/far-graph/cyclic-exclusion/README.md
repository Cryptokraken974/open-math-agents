# A local rotation on twelve far rows is impossible

Write the twelve endpoint labels as integers modulo 12, with antipodal mates. For i=0,...,11 let x_i be the far vertex labeled {i,i+1}. In any hypothetical Conway graph, the twelve sets of far neighbors N_D(x_i) cannot all be translates by i of a single set N_D(x_0). These are complete neighborhoods in the sixty-vertex far graph. The symmetry assumption concerns those twelve lists only. The near fibers, the other 48 far neighborhoods, and the full graph may be entirely asymmetric.

The proofs of the underlying far equations and incidences appear in ../triangle-tiling/far/README.md. The rotation assumptions fix a candidate D row and its translates. Every anchored row has two near neighbors in each of the two other fibers, with their combined multiplicities determined by its eight far neighbors. For rows i,j the common-neighbor equation fixes the sum of the overlaps of the signed fiber pairs. One pair of same-fiber near vertices may occur in at most one far row, since it already shares its central vertex. Cross-fiber pairs have at most two common far neighbors, with smaller budgets when a common neighbor or an adjacency is already prescribed.

**Generation.** ARBITRARY.md describes encoding the base neighborhood as five masks by cyclic distance. The twelve rows split their near colors independently. The global exchange of the fibers normalizes the first split. The case with identical signed pairs would require two doubled columns per row. That gives 24 double occurrences while the twelve columns each allow at most one. The exhaustive generator every.cpp leaves 6,290 distinct lists and 23,668 signed templates. The direct eight-element-subset generator independent_templates.cpp has a different enumeration and independently obtains both counts. AUDIT.md and audit.cpp explain the separately checked subfamily with rotation of each color. The general exclusion uses every.cpp and imposes no such color assumption.

**Extension checks.** For every further vertex y, candidate neighborhoods have eight different far vertices. Incidence with the fixed twelve must be reciprocal. Choose the two near pairs and subtract their contributions from the label budgets and from the twelve prescribed common-neighbor equations. The remaining choices form an integer exact multicover with one contribution for each candidate far neighbor and 24 bounded coordinates. single_target.cpp enumerates these choices by branching on an unmet coordinate. Repeating for all outside labels and stopping at the first failure rejects 23,348 templates; 320 admit at least one local row at every target.

For those 320, joint.cpp lists the choices at each further vertex. A pair of choices must agree on mutual adjacency, have different pairs in each near fiber, and give exactly the required total of adjacency and common neighbors for their two far vertices. Each remaining template has at least one pair of vertices for which no two choices are compatible. No continuation on 60 vertices is possible. The restrictions used at these additional vertices are necessary in every genuine completion and impose no rotation there.

**Replay, from this directory, with a C++17 compiler and gzip.**

    c++ -std=c++17 -O3 every.cpp -o /tmp/conway-prefixes
    /tmp/conway-prefixes > /tmp/conway-prefixes.txt
    gzip -dc every.txt.gz | cmp - /tmp/conway-prefixes.txt
    c++ -std=c++17 -O3 independent_templates.cpp -o /tmp/conway-independent-prefixes
    /tmp/conway-independent-prefixes
    c++ -std=c++17 -O3 single_target.cpp -o /tmp/conway-single-target
    /tmp/conway-single-target < /tmp/conway-prefixes.txt > /tmp/conway-single-output.txt
    c++ -std=c++17 -O3 joint.cpp -o /tmp/conway-joint
    /tmp/conway-joint < survivors.txt > /tmp/conway-joint-output.txt
    c++ -std=c++17 -O3 independent_pair.cpp -o /tmp/conway-pair-audit
    /tmp/conway-pair-audit survivors.txt joint-rejections.log

An independent check of the 23,348 empty single-vertex domains can also be run with:

    /tmp/conway-pair-audit single rejections.log < /tmp/conway-prefixes.txt

The single-target output records each rejected template or a full survivor record prefixed by “survivor”. The 320 corresponding complete generator records are in survivors.txt; they can be selected by ID from the generator output. The second run prints the two obstructed endpoint-pair masks for each of the 320. The stored logs give the counts and per-template obstructions. A separate verifier enumerates the far edges before splitting signs. It also verified all 23,348 individual rejections and reproduced the two domain sizes for each of the 320 last cases and checked all 3,522 pairs of options. See independent_pair.cpp and independent_pair.txt. These are exact finite computations with source and replay. They concern this single local pattern.
