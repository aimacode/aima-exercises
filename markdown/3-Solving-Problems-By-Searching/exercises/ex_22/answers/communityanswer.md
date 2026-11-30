Take a state space that is a single chain: states $s_0, s_1, \dots, s_n$, where $s_0$ is the initial state, each $s_i$ ($i < n$) has exactly one successor $s_{i+1}$, and the only goal is $s_n$ (branching factor $b = 1$).

- Depth-first search goes straight down the chain and expands $n + 1$ nodes: $O(n)$.
- Iterative deepening search runs depth-limited search with limits $0, 1, \dots, n$; the run with limit $\ell$ expands $\ell + 1$ nodes, so the total is $\sum_{\ell=0}^{n} (\ell + 1) = (n+1)(n+2)/2$: $O(n^2)$.

The usual argument that the repeated work of iterative deepening is negligible relies on the number of nodes growing geometrically with depth ($b \ge 2$), so that the last iteration dominates; with $b = 1$ every level has the same size and the repetitions add up to a quadratic factor. The same happens, less extremely, in any space whose deep goal lies in a narrow tree with branching factor close to 1, or when DFS happens to choose the right branch first: e.g., a tree with branching factor $b$ in which the leftmost path of depth $n$ leads to the goal, DFS expands $n + 1$ nodes while iterative deepening expands on the order of $b^{n-1}$ in its earlier iterations.
