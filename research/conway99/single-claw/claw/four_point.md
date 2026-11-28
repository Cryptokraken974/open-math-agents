# One four-point inequality characterizes the Conway exterior

For a simple 12-regular graph H on 84 vertices, write s(i,j)=H_ij+(H²)_ij for distinct i,j, and put s(i,i)=0 when treating s as a distance. **H extends to a rooted Conway graph if and only if the following one inequality holds for every four distinct indices**, in every choice of center d:

    s(a,b)+s(a,c)+s(b,c) − s(d,a)−s(d,b)−s(d,c) ≤ 2.                 (1)

No separate diameter, lower or upper codegree bounds are hypotheses. Equivalently, for each v=e_a+e_b+e_c−e_d we require vᵀ(H²+H)v≤52. The diagonal entries of the actual matrix H²+H are 12.

## From the inequality to a pseudometric with diameter at most three

The off-diagonal scores are nonnegative integers, bounded by 13, and their sum at every vertex is 144 by 12-regularity. Fix i,j,d and sum (1) over the other 81 choices of c. The resulting inequality is

    79s(i,j) − 81(s(i,d)+s(j,d)) ≤ 18.

If s(i,j) exceeded s(i,d)+s(j,d) by at least one, the left side would be at least 81−2s(i,j)≥55. Hence s obeys the triangle inequality. Summing it over all 82 other intermediate vertices gives 84s(i,j)≤288, so s≤3. Score zero is an equivalence relation after setting the diagonal distances to zero. Two members of the same class have equal distances to every outsider. Two distinct zero-class members are nonadjacent in H and share no H-neighbor, so their closed H-neighborhoods are disjoint. A zero class has at most six members since 7·13>84.

Let E join pairs at score zero or one, Z join pairs at score zero, and F join pairs at score three. The integral symmetric matrix

    D = 10I+2J−H²−H = E+Z−F

has zero diagonal and constant row sum 22, even though it can have negative entries. Its nonprincipal eigenvalues are at most 41/4 since 10−t−t²≤41/4 for real t. For any vertex set A its cut weight in D is at most twice its E-cut (Z is a subgraph of E). The centered indicator Rayleigh bound gives

    cut_E(A) ≥ cut_D(A)/2 ≥ (47/8)|A|(84−|A|)/84.                   (2)

In particular E is connected. It is claw-free: at a claw with center d each leaf has distance at most one to d and each pair of leaves has distance at least two, violating (1).

## Clique and degree bounds in E

For an E-clique C of size c, the entries of D on its distinct pairs are at least one. Centering its indicator in the D-Rayleigh quotient gives

    c−1 ≤ 41/4+(47/4)c/84,

so c≤13. Put h=H1_C, e=e(H[C]) and z=e(Z[C]). Then Σh=12c and Σh²=c²+11c−2e−2z, by adding the pair scores inside C. At c=12 or 13 this gives

    Σ(h−1)(h−2) = 12−2e−2z.

The left side is nonnegative, and is at least 2(c−2e) because at least c−2e points of C are isolated in H[C]. Thus e≤6−z and e≥c−6+z. It follows that c=13 is impossible, and that every 12-clique has z=0.

For a vertex x lying in a zero-class of size r, the row-sum relation gives degree_E(x)=22−(r−1)+degree_F(x)≥17. To bound the degree from above, take A=N_E(x) and a=|A|. The triangle inequality gives s(i,j)≤2 on A, so D[A]≥E[A] entrywise. Claw-freeness makes the complement of E[A] triangle-free. By Mantel's theorem it has at most a²/4 edges. The Rayleigh bound on the centered indicator of A now gives

    (a−2)/2 ≤ 2e(E[A])/a ≤ 1_AᵀD1_A/a ≤ 41/4+(47/4)a/84.

Thus a≤3780/121<32. We have 17≤degree_E≤31.

## Expansion forces quasi-line neighborhoods

For any induced subgraph W of the claw-free E, choose a maximum independent set I of size m. Every point outside I is adjacent to one or two members of I. For each member i, its private neighbors whose only I-neighbor is i form a clique: two nonadjacent ones would replace i to enlarge I. Including i this clique has size at most 12, so there are at most 11m private points. The remaining outside points contribute two incidences to I, while I sends at most 31m incidences. Therefore

    |W| ≤ m + (11m+31m)/2 = 22m.

In particular α(E)≥4. If E were not quasi-line, Fouquet's lemma supplies an induced five-wheel centered at a point with non-quasi-line neighborhood. The strip lemma of Faenza, Oriolo and Stauffer then gives an induced subgraph on S of independence number at most three, with that center in its core. No core vertex sees outside S, and all cut edges pass through at most two boundary cliques. Each such clique and its external neighbors together form one clique. See Lemma 3.1, Lemma 6.4, and Definition 6.1 of the [authors' manuscript](https://www.epfl.ch/labs/disopt/wp-content/uploads/2018/09/fos_jacm_submitted.pdf).

Since the center has degree at least 17, |S|≥18, and the independence estimate gives |S|≤66. Each boundary clique of size b contributes at most b(12−b)≤36 edges to the cut, for at most 72 altogether. But (2) gives

    cut_E(S) ≥ 47·18·66/(8·84) > 83.

This contradiction makes E quasi-line.

## Automatic elimination of scores zero and three

Suppose a zero-class has size r≥2. All its points are true twins in E. Every maximal clique containing one of them therefore contains all r of them, and has size at most eleven since a 12-clique contains no zero pair. For any class member x, the two cliques covering N_E[x] in the quasi-line graph can be taken maximal and through x. Their overlap contains the whole class, so degree_E(x)≤11+11−r−1=21−r. The row-sum identity requires degree_E(x)≥23−r. Therefore there are no zero pairs. Now degree_E(x)=22+degree_F(x), and any quasi-line neighborhood is covered by two cliques that, together with x, have size at most 12 each. Hence degree_E(x)≤22 and F is empty.

The scores are consequently all one or two. E now equals D and its neighborhoods are quasi-line. The [clique intersection and reconstruction proof](neighborhood_coloring.md) recovers the fourteen incidence labels and hence the full Conway graph. In the other direction a genuine exterior has scores one or two and its score-one graph is the line graph of K14 minus a perfect matching. That graph is claw-free since an edge has just two endpoints. For scores one and two, (1) can fail only when the three leaves are pairwise at distance two and are all at distance one from the center. This is exactly a claw. This proves necessity and completes the equivalence.
