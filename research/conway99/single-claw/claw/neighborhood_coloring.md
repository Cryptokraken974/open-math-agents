# A local two-coloring characterizes Conway exteriors

Suppose H is 12-regular and simple of order 84, and every distinct pair has adjacency plus common-neighbor count in {1,2}. Let D join exactly the pairs of score one. Then H extends to a rooted Conway graph if and only if for every x, the complement of D on the 22 neighbors of x is bipartite. In standard terminology this says D is a quasi-line graph.

## The clique cap and its equality case

D=10I+2J−H²−H is 22-regular, and its nonprincipal eigenvalues do not exceed 41/4. Centering the indicator vector of a clique gives its size at most 13. For any clique C of size c put h=H1_C, and let e count edges of H internal to C. We have Σh=12c and Σh²=c²+11c−2e by the defining D identity. Thus for c in {12,13},

    Σ(h−1)(h−2) = 12−2e.

Every summand is a nonnegative integer. At least c−2e members of C have h=0 and contribute 2 each. Consequently e≤6 and e≥c−6. This excludes c=13. For c=12, e=6 and each h is 1 or 2. Within C it averages 1, so H induces a perfect matching on C. Exactly twelve vertices outside C have h=1, because Σh=144. Let their set be T_C. Then

    H1_C=2·1−1_C−1_{T_C}.

No property of the subgraph on T_C is assumed. This equality-case lemma also appears in the preceding round's six-star criterion.

## The allowed intersections

For two distinct 12-cliques C,C' write P=C minus C', P'=C' minus C, and s=|P|=|P'|. Let b count D-nonedges between P,P', and t=|P intersect T_C'|. Symmetry of H and the clique formula show that t=|P' intersect T_C|. For w=1_C−1_C', direct summation gives

    wᵀDw=2(b−s),       wᵀHw=2(t−s).

For the second identity, use Hw=−w−1_{T_C}+1_{T_C'}, with T_C disjoint from C and T_C' disjoint from C'. The same relation gives T_C−T_C' as an indicator difference equal to −(H+I)w. Since (H+I)²=11I+2J+H−D,

    12−|T_C intersect T_C'| = 11s−b+t.

Thus s²≥b≥11s−12. The only integer possibilities are s=1 or s≥10. Thus distinct 12-cliques intersect in at most two points or in exactly eleven. The case of eleven requires an additional argument in a quasi-line D.

## A near intersection forces at least 88 claws

Two distinct twelve-cliques with eleven points in common give a set S of size thirteen inducing exactly one missing edge uv: a full clique of thirteen is impossible. Put y=(2H+I)1_S. Since (2H+I)²=41I+8J−4D, direct summation gives Σy=325 and Σ(y−4)²=13. The thirteen entries in S are odd. They must differ from 4 by one, while all outside entries equal 4. The sum forces exactly one p in S with y_p=5. Consequently H1_S=2·1−1_S+e_p. Applying H and adding H1_S gives (H²+H)1_S=24·1+H e_p, and therefore

    D1_S = 10·1_S + 2·1 − H e_p.

In particular each outside vertex sees at most two points of S in D. Each of the eleven core points x in S other than u,v has exactly ten D-neighbors outside S, giving 110 incidences. Each tip u,v has only eleven D-neighbors outside S. An outside point seeing a tip sees at most one core point, so at most 22 of the 110 core incidences can have an external endpoint adjacent to either tip. For each of the other at least 88 incidences, x is the center of a claw with leaves u,v and the outside point. These induced claws are distinct.

Consequently in a claw-free D (in particular a quasi-line D) distinct twelve-cliques intersect in at most two points. Bare pair counts place no such restriction on the overlap-eleven case by this argument.

## Reconstruction from local two-colorings

A genuine exterior has D the line graph of K14 minus a matching. At each point the other edges through its two endpoints give the two colors in the neighborhood-complement test.

Conversely each bipartition of a neighborhood complement partitions 22 neighbors into two D-cliques. Neither part may exceed eleven since adding x gives a clique. Both must have eleven vertices, so the two 12-cliques through x obtained this way meet only at x and cover its closed neighborhood. If there were a third 12-clique through x, it would meet each of the first two in at most two points including x, and could contain at most three points. Hence the two 12-cliques through x are unique.

The 12-cliques are the labels of a recovered root graph, each point of D giving one edge between its two labels. Distinct points cannot give parallel edges since the two cliques through either meet only at that point. Every pair of neighbors in D (as an edge of D) shares one of the labels by the covering property. There are 84 root edges and each label occurs twelve times, hence fourteen labels and a simple 12-regular root. It is K14 minus a perfect matching. The earlier integral quotient proof gives the missing fifteen vertices of the Conway graph exactly. [Integral quotient argument](https://github.com/Cryptokraken974/open-math-agents/blob/d065a056c7a4734c0785d166988a3cb6d0cdc485/research/conway99/spectral-band/outer_packing_proof.md).

A failure of the coloring test is witnessed by an odd cycle in the complement of a single neighborhood, after computing the pair scores. No finite classification of claw-free or line graphs is used.
