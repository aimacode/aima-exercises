For $0 \le w < 2$, dividing by $2 - w > 0$ does not change the order in which nodes are expanded, so the algorithm behaves like best-first search with

$$f'(n) = g(n) + \frac{w}{2-w}\,h(n),$$

i.e., weighted A* with weight $W = w/(2-w)$, which goes from $0$ (at $w = 0$) to $\infty$ (as $w \to 2$).

**Completeness.** For $0 \le w < 2$ the term $(2-w)g(n)$ grows without bound along every infinite path (assuming step costs at least some $\epsilon > 0$, finite branching factor, and $h \ge 0$), so, as for A*, every node with $f$ below the cost of a solution is eventually expanded and a solution is found: the algorithm is complete. For $w = 2$, $f = 2h$ ignores the path cost; this is greedy best-first search, which is complete only in finite state spaces with graph search, and can follow an infinite path in an infinite space. (For $w > 2$ the weight of $g$ is negative and the search prefers long paths, and for $w < 0$ it prefers nodes far from the goal; neither is a sensible choice.)

**Optimality.** With admissible $h$, the algorithm is optimal for $0 \le w \le 1$. Then $W \le 1$, so $W h$ is also admissible (it is at most $h$, which never overestimates), and A* with an admissible heuristic is optimal (for graph search one needs $h$ consistent, and $W h$ is then consistent too). For $1 < w < 2$, $W > 1$ and $W h$ may overestimate, so the solution need not be optimal, although its cost is at most $W$ times the optimal cost.

**Special cases.**

- $w = 0$: $f = 2g$, which orders nodes as $g$: **uniform-cost search**.
- $w = 1$: $f = g + h$: **A\* search**.
- $w = 2$: $f = 2h$, which orders nodes as $h$: **greedy best-first search**.
