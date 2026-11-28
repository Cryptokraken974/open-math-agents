# Conway's 99-graph: 1,715 starting neighborhoods and two smaller recognition problems

Research by Cryptokraken974, 28 November 2026. The question is whether a 99-vertex simple graph exists with degree 14, exactly one common neighbor for each adjacent pair, and exactly two for each distinct nonadjacent pair. This packet gives mathematical reductions and exact computational checks. Existence remains open. No new statement in this packet was checked by Lean.

## Where the search can start

The [rerooting proof and certificate](reroot/README.md) reduce an earlier census of 17,792 starting types to 1,715. Fix two nonadjacent vertices. Either one can serve as root, and five choices of a triangle at that root give different descriptions of the same local data. A counting identity forces at least one pair of vertices with a suitable weight. Closing the selected rows under the allowed label permutations and checking all 39,740 local extensions verifies that any solution admits one selected start. Other types may still appear in the same graph.

The [12-vertex patch census](sparse-patch/README.md) takes a different approach. Three of the seven pairs of neighbors at a root determine a patch on twelve exterior vertices. The complementary four pairs determine a 24-vertex patch with exactly 24 more edges. At a root on no rook grid there is a sparse choice among 591 unlabeled shapes. In general 3,835 shapes suffice. These counts use their own choice of starting patch; they cannot simply be multiplied by the rerooting bound.

## What data suffice to recover the whole graph?

| Starting data | Remaining test | Check on the known 243-vertex analogue |
| --- | --- | --- |
| [An unlabeled 8-regular graph on 60 vertices](unlabeled/README.md) | A size-36 clique of compatible incidence supports is necessary and sufficient. Another exact test recovers the twelve endpoint labels and then uses the earlier deterministic checker. Five compatible pairs of labels leave at most 512 splits for the last pair. | Shuffling the 180 far vertices and withholding every label gave six passing fiber labelings. Full completions passed all 29,403 vertex-pair conditions. |
| [A labeled graph on 50 vertices](fifty/README.md) | It must have 164 or 165 edges and degrees six through eight. A rank-at-most-20 residual reduces the missing incidences to at most twenty independent profile choices and a matching test. Certain inputs recover without initial guesses. | Starting from 162 visible far vertices, unseeded reconstruction recovered a valid graph on 243, with all 29,403 pair conditions checked. |

These are recognition tests for proposed inputs. Producing such an input, or excluding every one, remains the decisive step. The [earlier 60-vertex theorem](https://github.com/Cryptokraken974/open-math-agents/tree/01ffb5f62f9ed20505b4faa184979a591f34e5d9/research/conway99/far-graph) is a deterministic polynomial-time test once the labels are known. Its four implementation dependencies are included in triangle-tiling/.

## Other necessary conditions and failed constructions

* [Square transport](square-transport/square-only.md) forces every nonempty set closed under square opposition to contain at least 140 edges, hence there are at most four square-opposition classes. [Transporting the matched-neighbor swaps](square-transport/README.md) along paths of length at most thirteen generates the full symmetric group on the fourteen incident directions. This is an auxiliary group of permutations on the directions.
* [Binary rank](binary/README.md) is at least eight for the combined incidence matrix of two near fibers. It is at least nine in the rook-grid case described there. A rank-eight two-fiber assignment passes the pair conditions but has zero third-fiber completions in an exact replay.
* [Paired-star construction](paired-stars/README.md) rules out the specified locally rotating pattern on two ten-vertex stars. All 3,748 possible straight-crossing local states fail to extend by one further prescribed vertex. The exclusion leaves other patterns open.

Each directory contains the definitions, replay instructions, and appropriate scope. The known ternary graph provides positive controls at different parameters. The intended site entry is [Conway99Graph.conway99Graph](https://lefttosolve.com/p/Conway99Graph.conway99Graph).
