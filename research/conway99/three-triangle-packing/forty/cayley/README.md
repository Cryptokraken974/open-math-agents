# No Cayley graph can serve as the 40-point starter

In a putative Conway graph, the 40-point induced graph H associated with any two root axes cannot be a Cayley graph. The non-grid branch is irregular. The proof for the remaining 5-regular grid branch checks every order-40 group, allowing the other 59 vertices and the endpoint labeling to break every symmetry. The checks impose necessary conditions only; exclusion follows because no candidate passes. This scope concerns a local induced Cayley graph and has no transitivity hypothesis on the full graph.

## Candidates and spectral filters

GAP's Small Groups library lists fourteen groups of order 40. The supplied 14 multiplication tables and generating lists of automorphisms come from that library. Table byte 40a+b is the product of a and b, and the identity index is zero. We enumerate *every* inverse-closed five-subset S avoiding the identity, including nongenerating sets. The Cayley graph uses edges (x,xs). For each y≠0 we require adjacency(0,y)+|N(0)∩N(y)|≤2. Transitivity propagates all such bounds. An equitable quotient of H is J4+M for the opposite-class matching M. Thus eigenvalue 1 must occur and −1 must have multiplicity at least two. Rank modulo 101 gives a first safe filter. We use only explicitly verified group automorphisms to collect surviving sets into orbits.

Every nonprincipal H eigenvalue must be in [−4,3] by interlacing with the full graph. Using integer counts of closed walks at the identity, multiplied by 40, Newton's identities compute the exact characteristic polynomial. Remove one root 5. For the remaining real-rooted polynomial f, being zero-free outside [−4,3] is equivalent to all coefficients of f(3+t) and (−1)^deg(f) f(−4−t) being nonnegative. Test the exact required multiplicities of 1 and −1 also. Of the 99,182 starts, just 12 group-automorphism orbits remain, altogether 440 original connection sets, all from SmallGroup(40,12).

The four-color quotient corresponds to two independent signed indicator differences a,b in the −1 eigenspace and their entrywise product in the 1 eigenspace. Enumerate every ±1 eigenvector by prescribing signs at free coordinates of the modular system; fix a global sign, and test the original integer equations. Thus every true partition is examined. Keep the resulting four classes of ten up to color permutation, verifying their internal matching degrees. All twelve graph representatives together admit 42 such partitions.

## Gram completion by ten root neighbors

Label a grid by 0 through 8 in row-major order. The distinguished center is 0 and the four grid points not neighboring it are 4,5,7,8. Label the four classes by these points, using the crossing with degree two to identify opposite pairs. Different compatible orderings are equivalent by a grid symmetry fixing the distinguished center. Add the grid and connect all forty vertices to their prescribed grid neighbors. For its adjacency P the 49-point Gram K=27I−9P+J is a principal submatrix of the full negative-eigenspace Gram of rank 44. Check its rational rank, positivity, and a modular prime where the rank agrees.

Each of the ten retained root neighbors p has only the center 0 as grid neighbor. Its neighbors among the forty form an eight-set s, with two in each of the four classes. If two elements of s lie in one class, they share both p and their grid neighbor, requiring zero for their adjacency-plus-common-neighbor score within H. Other pairs in s have score at most one. Each core vertex x also obeys |N_H(x)∩s|+[x∈s]≤2. Enumerate the eight-sets under these necessary constraints. For their 49-vector b=1−9·1_{s∪{0}}, require b∈im K; modular form is necessary because the modular and rational ranks agree. A rational inverse on a principal independent set evaluates the form g(s,t)=b_sᵀK⁺b_t exactly there. The exact norm deficit d_s=28−g(s,s) must be nonnegative and vanish at rank 44. Sixteen partitions have fewer than ten available supports.

Two of the proposed root neighbors are mates iff their supports are disjoint, else they meet in exactly one core point. This follows because the forty labels are all nonmate pairs. Their target full dot is −8 for disjoint supports and 1 for supports intersecting once. Let D be that dot minus g(s,t). The two residual vectors in dimension 44−rank(K) must satisfy D²≤d_s d_t, with equality when the dimension is at most one. Reject other overlaps and test this inequality exactly. Seek five disjoint mate pairs of supports whose cross pairs all have intersection one and pass the residual test. The depth-first search picks the least currently selected index and joins it to each admissible mate. It then restricts to their common nonmate neighbors. This visits every valid solution. For the 26 remaining partitions the search finds zero ten-star labelings. Intermediate partial sets do not assert extendibility.

## Replay

Python 3.10+ and a C++17 compiler suffice with the included group tables. From this folder run:

    c++ -std=c++17 -O3 census.cpp -o /tmp/conway-forty-cayley
    /tmp/conway-forty-cayley > rank-survivors.txt 2> new-rank-counts.txt
    cmp rank-counts.txt new-rank-counts.txt
    python3 spectrum.py
    python3 colors.py
    python3 gram.py
    python3 norms.py
    python3 join.py

The successive scripts write their intermediates locally. colors.py also uses unsplit.py one directory above. To regenerate GAP's multiplication tables and automorphisms with its Small Groups library, run gap -q -A < tables.g and gap -q -A -x 1000 < aut.g > aut.txt. The scripts include direct group law checks on every automorphism used. The files ending in counts.txt record the exact census, step by step.
