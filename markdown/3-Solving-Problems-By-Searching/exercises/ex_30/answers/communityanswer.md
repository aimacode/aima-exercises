Consider, for a given $d \ge 1$, the complete binary tree of depth $d$, whose states are the sequences of at most $d$ binary digits (the empty sequence being the initial state and the two actions appending a 0 or a 1), with every step costing 2 and every state at depth $d$ being a goal. The optimal cost from a node $n$ at depth $k$ is then $h^\*(n) = 2(d-k)$, and the cost of an optimal solution is $C^\* = 2d$. Take as heuristic

$$
h(n) = \begin{cases} h^\*(n) - 1 = 2(d-k) - 1 & \text{if } k < d, \\ 0 & \text{if } k = d. \end{cases}
$$

The error is $|h(n) - h^\*(n)| \le 1$, and since $h^\*(n) \ge 2$ for every non-goal node one has $1 \le \log_2 h^\*(n)$, so that the error is within $O(\log h^\*(n))$ (it is even bounded by a constant). The heuristic is admissible and consistent: for a step from a node at depth $k < d-1$ one has $h(n) = 2 + h(n')$, and for a step into a goal $h(n) = 1 \le 2 + 0$.

For every node $n$ at depth $k<d$ one has $f(n) = g(n) + h(n) = 2k + 2(d-k) - 1 = 2d-1 < C^\*$. Since A\* with a consistent heuristic expands every node with $f(n) < C^\*$ before it selects a goal for expansion, it expands all the $2^{d}-1$ nodes of depth less than $d$, i.e., exactly as many as uniform-cost search, independently of how ties are broken. The example shows that a small relative error does not help when the space has many paths whose cost is within that error of the optimum. The number of expanded nodes depends on how many nodes have $f(n) < C^\*$, and here these are all the nodes above the goals.
