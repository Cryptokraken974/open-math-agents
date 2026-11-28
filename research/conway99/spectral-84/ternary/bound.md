# Exact limit for 99 vertices selected from the ternary graph

Let A be the adjacency matrix of any strongly regular graph with parameters (243,22,1,2). For the indicator x of any 99-element subset put t=(A−4I)x, and let m be the number of induced edges. The entries of t are integers. From A²+A=20I+2J one obtains

    sum(t) = 18·99,
    sum(t²) = 36·99 + 2·99² − 18m,
    sum_i (t_i−7)(t_i−8) = 18(558−m).

Every summand in the last identity is nonnegative. Thus m≤558. The supplied example attains equality in the ternary Golay graph. Run python3 attain558.py --export edges.txt to construct and independently check it, and python3 exchange_barrier.py edges.txt to verify the exchange barrier for this particular extremizer. The bound concerns induced subgraphs of the stated host family.
