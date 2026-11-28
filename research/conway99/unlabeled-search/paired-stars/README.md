# A twenty-row paired-star obstruction with no symmetry on the final forty rows

Use the sixty-vertex far graph D of a distinguished Conway triangle (r,u,v). Its labels are the nonmate pairs in the first twelve-point fiber. Pick one mate pair p,p′ and write the other ten labels as (j,s) with j modulo 5 and s in {0,1}, so the mate changes s only. Write S_w for the ten far vertices {w,q}, one per other label q, for w=p,p′. The remaining forty far vertices are the nonmate pairs of the ten other labels. The two near incidence pairs A_x,B_x of a far vertex are its neighbors in the other two twelve-point fibers, each indexed by the first-fiber labels. Counting full common neighbors gives

    |x ∩ y| + |A_x ∩ A_y| + |B_x ∩ B_y| + |D(x) ∩ D(y)| + [x∼y] = 2

for distinct far vertices x,y. The mixed label equation prescribes the total multiplicity of label v among A_x,B_x and the labels of D-neighbors of x to be 2−[v or its mate belongs to x].

**Theorem.** Suppose the crossing between S_p and S_p′ joins each {p,q} with {p′,q}. It is impossible that adding one to j carries the full far-neighbor lists and the two signed near-incidence pairs of each of the twenty star rows to those of its translate. This is a local symmetry assumption only. No symmetry is imposed on the other forty far rows or the full graph. The theorem does not exclude other crossings or an arbitrary star.

## An unconditional test on two opposite stars

In any compatible D write t=[S_p contains five internal edges], t′=[S_p′ contains five internal edges] and let k be the number of edges between the two stars. The crossing is a matching by the mixed quota at a mate label. If a,b are the indicators that the u- and v-fiber matchings pair p with p′, and f,g are the indicators of the two cross-fiber pairs u_p–v_p′ and u_p′–v_p, the linear near formula gives k=8+a+b+f+g. Thus 8≤k≤10. The near cross-edge u_p–v_p is present precisely for t=1, and likewise at p′. The three central vertices and the six near vertices with these two labels span exactly 14+a+b+f+g+t+t′=6+k+t+t′ edges. Since 17 is impossible, **k+t+t′ cannot equal 11**. This rejects both the combination of a perfect crossing with just one internally perfect star and the combination of a nine-edge crossing with two internally perfect stars. A perfect crossing and one internally perfect star force two perfect stars and a full rook grid. Conversely a full grid on these labels forces k=10 and t=t′=1 by the same edge count. For two nonmate labels i,j, define k_ij=(EᵀDE)_ij and define t_i,t_j the same way. These stars overlap at the point {i,j}, so k_ij is an incidence-matrix entry. The corresponding nine-set edge count is k_ij−1+t_i+t_j: its mandatory base consists of the three central edges, six fiber attachments and four edges p–u_p,p–v_p, and the number of additional edges is (k_ij−14)+t_i+t_j. This set cannot have eighteen edges either. An eighteen-edge nine-set is a rook grid; the central triangle would be one of its lines and the two neighbors of r off that line, i and j, would have to be adjacent. They are nonmates. The nine-point density bound therefore gives **k_ij+t_i+t_j≤17**. All these restrictions apply to any valid D and are independent of the fivefold symmetries in the enumeration.

## A rotation closes a grid

Already on one star S_p, column p of either A or B can occur at most once: the ten rows all see p, and p is adjacent to the corresponding second/third-fiber vertex of label p. For column p′, the root mate p′ is already one common neighbor of p and that near vertex of label p′. Hence each of these columns can occur at most once in the star as well. Local signed fivefold rotation forces their numbers of occurrences to be multiples of five, so all four counts vanish. The mixed equations at the star therefore impose one intra-star neighbor and one opposite-star neighbor on each row. Reciprocity and the upper bound of one force the latter to be a crossing matching.

The near vertices u_p,v_p must be adjacent: the edge from p to u_p needs a triangle, there is no far point in the star seeing u_p, and its only possible near common neighbor is v_p. Similarly the additional common neighbor of p and u_p′, besides the first-fiber mate p′, must be u_p because the crossing already uses u_p–v_p. Thus u_p,u_p′ are matched internally, and so are v_p,v_p′. The nine points on the original triangle and these six near vertices have 17 prescribed edges; the last edge u_p′v_p′ closes a 3-by-3 rook grid by the preceding [no-17-edge theorem](https://github.com/Cryptokraken974/open-math-agents/blob/962196aefd1543c86b9841b8de640ff811f52e1b/research/conway99/single-claw/nine-vertex/dense-nine.md). Every outside vertex sees exactly one point of that grid: it sees at most one because the rook grid already supplies its prescribed common neighbors for every pair, and the number of leaving edges is 9(14−4)=90 for ninety outside vertices. In particular the forty core vertices see exactly one of u_p,v_p,u_p′,v_p′. Their prescribed total of four incidences at p,p′ then gives exactly **three D-neighbors in the twenty star rows**. The calculations below also check this total directly from counts on S_p and S_p′. If the crossing between the stars is straight, the new central triangle (r,p,p′) has a near triangle for each of its twelve first-fiber labels. For each q among the ten other labels use q,{p,q},{p′,q}; the old central vertices u,v supply the other two via the grid. Thus this local configuration belongs to the previously identified aligned-triangle branch (and it forces a spread of 33 triangles).

## Independent five-orbit encoding on one star

A rotation-equivariant matching on ten points in two length-five orbits must pair across the orbits, by a shift m: (j,0) meets (j+m,1). The straight crossing prescribed in the theorem is fixed. Each representative row therefore chooses six distinct core neighbors (the other two D-neighbors are already known) and its two ordered near pairs A,B among the other ten labels. The mixed quotas determine A+B from the six core labels, the row's internal partner and its crossing partner.

Represent each row by its ten marks on the forty core points, ten second-fiber labels and ten third-fiber labels. There are twelve position orbits of size five. Within one five-orbit, each pair of different rows must overlap in precisely one mark: it already shares p, has no other first-fiber point in common, is nonadjacent, and the internal/crossing matchings have no common neighbor on the two stars. For the numbers k of marks in each position orbit this gives Σ k(k−1)=4 and Σk=10. Exactly two position orbits occur twice and six once. For the two row representatives from the different q-orbits, the five relative overlaps total four; precisely the matched shift requires zero. Since two eight-element supports in twelve positions already intersect in at least four points, their supports cover all twelve and share precisely four, all singly in each. The four near position orbits each have total multiplicity two: at each q other than p,p′, the star has at most two occurrences of each near color, and its twenty appearances are spread over ten labels. The core position orbits therefore have multiplicities one or two, four of each.

## Joining and checking the stars

All shifts of the two star matchings are equivalent to one of (0,0), (0,1), (1,1), (1,2) and (1,4). Multiplying j by any unit modulo five scales both shifts, and the two fixed stars can be exchanged. For the cross pair ({p,i},{p′,j}) the required marked overlap is

    2 − 2[i=j] − [j=m(i)] − [i=m′(j)],

where m,m′ denote the two matching maps. The first two coincidences are the shared label and the straight crossing edge; the other two count common neighbors on the known stars. Joining individual templates that give the complementary counts on the eight core position orbits implements the three-neighbor condition at each core point. The enumerator tests all twenty-five relative pair constraints per pair of five-row orbits by rotation. Finally every near-symbol pair count in the resulting twenty rows must respect its available budget. Same-fiber symbols allow at most one common far point. Cross-fiber symbols allow two except at equal labels or at mated labels when one symbol is in the first fiber, where they allow at most one.

| Matching shifts | Individual templates, in each star | Pairs with complementary core counts | Pass all far-pair equations | Pass near caps |
|---|---:|---:|---:|---:|
| 0,0 | 96,436 / 96,436 | 361,933,568 | 6,016 | 3,712 |
| 0,1 | 96,436 / 487,064 | 1,826,170,576 | 0 | 0 |
| 1,1 | 487,064 / 487,064 | 9,134,616,304 | 0 | 0 |
| 1,2 | 487,064 / 487,064 | 9,279,744,800 | 12 | 8 |
| 1,4 | 487,064 / 487,064 | 9,237,244,984 | 36 | 28 |

For any remaining core vertex y, reciprocity fixes its three star neighbors, leaving five core neighbors. Enumerate these five subject to their mixed label caps. Subtract their contributions from the mixed counts to get C_y, and enumerate the at most six possible signed splits into A_y,B_y. Check its common-neighbor equations with all twenty known rows, and reject reused near pairs. This is an unrestricted individual extension. Among the 3,712 straight/straight templates, 3,640 cannot add the first core vertex and the remaining 72 cannot add the next tested orbit representative. In both nontrivial twisted surviving classes every template fails at the very first core vertex {0,1}. These are finite computational exclusions, not a Lean theorem.

## Replay

With a C++17 compiler, run from this folder (up to several minutes, depending on hardware):

    c++ -std=c++17 -O3 paired.cpp -o /tmp/conway-paired
    c++ -std=c++17 -O3 extend.cpp -o /tmp/conway-star-extension
    /tmp/conway-paired 1 2 > /tmp/conway-pair-12.txt
    /tmp/conway-star-extension 1 2 < /tmp/conway-pair-12.txt
    python3 audit.py 1 2 /tmp/conway-pair-12.txt

Repeat for the other four shift pairs. audit.py tests failure at {0,1} by default. For the straight case use python3 audit.py 0 0 straight.txt.gz straight-failures.txt to verify the individually specified obstructed rows. The supplied shift-1-2.txt and shift-1-4.txt record the 36 surviving twisted templates. The independent Python audit first confirms all 190 equations and all mixed quotas of the given twenty rows, then chooses the two sign pairs FIRST and uses an exact multicover to place the five missing neighbors; it excluded the specified new row in all 3,748 cases. For the large straight/straight case the extension census can also be reproduced from the compressed templates by piping gzip -dc straight.txt.gz into the compiled extension program with arguments 0 0. All numerical exclusions apply to only the given local construction family.
