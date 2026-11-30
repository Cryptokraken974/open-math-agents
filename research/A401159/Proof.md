# Both fixed-column conjectures of OEIS A401159
30 November 2026

Let T(n,m) count binary matrices with n labeled rows and m labeled columns, each row and each column containing at most two ones. Let B=1+n+binom(n,2)=1+n(n+1)/2. A column may have empty support, one row, or a pair of rows, giving B choices.

For two columns the row condition holds automatically. Thus T(n,2)=B²=A086601(n).

For three columns start with B³ independent choices. A row is forbidden precisely when all its entries are ones. For a fixed forbidden row each column is allowed either no further one or one more in any of the n−1 other rows. Thus the three columns give n³ choices. There are n possible forbidden rows. Two specified forbidden rows fill every column to capacity, giving exactly one matrix. Three forbidden rows are impossible. Inclusion-exclusion now gives

T(n,3)=B³−n⁴+binom(n,2)
=(n⁶+3n⁵+n⁴+13n³+22n²+8n+8)/8.

Both formulas also hold for zero rows. The coefficients agree with both conjectures in the entry.

The same argument generalizes. For r≥1 and r+1 columns, place the limit r on each row and column. The only forbidden row is an all-one row. For j prescribed forbidden rows, each column has sum_{i=0}^{r-j} binom(n-j,i) choices, where out-of-range binomial coefficients are zero. The exact count is the sum over 0≤j≤min(n,r) of
(-1)^j binom(n,j) (sum_{i=0}^{r-j} binom(n-j,i))^(r+1).
This last generalization is a written proof.

Sources: https://oeis.org/A401159 and https://oeis.org/A086601 . R. J. Mathar's earlier enumeration (https://oeis.org/A247158/a247158.pdf, Table 2) gives a general counting method and numerical values. The A086601 entry already cross-references its second column. We claim no priority over that enumeration.
