**a.** The algorithm expands nodes in order of increasing path cost; therefore the first goal it encounters will be the goal with the cheapest cost.

**b.** It will be the same as iterative deepening, $d$ iterations, in which $O(b^d)$ nodes are generated.

**c.** In the worst case, the number of nodes whose path cost is at most the optimal cost $C^*$, i.e., up to $O(b^{1+\lfloor C^*/\epsilon\rfloor})$: with step costs drawn from a continuous range, almost all path costs are distinct, and each iteration raises the limit only to the next path cost, so it may add a single new node.

**d.** Implementation not shown.
