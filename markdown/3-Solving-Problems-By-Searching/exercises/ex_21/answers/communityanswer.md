**a.** Let $L_0 < L_1 < \cdots$ be the successive limits, with $L_0 = 0$, and assume that every step cost is at least some $\epsilon > 0$ (and that the branching factor is finite, so that each iteration ends). We first remark that no node has a path cost strictly between $L_i$ and $L_{i+1}$. In fact, take such a node of minimum depth. Its parent has a smaller cost (costs are positive), which by the minimality of the depth is not in the interval and is therefore at most $L_i$, as are the costs of all its ancestors, since the costs grow along a path; therefore the parent would have been expanded in iteration $i$, and the node itself would have been discarded there with a cost smaller than $L_{i+1}$, which is by definition the smallest discarded cost. Iteration $i$ generates every node of cost at most $L_i$, and therefore if it finds no goal the optimal cost $C^\*$ is larger than $L_i$, and hence (by the previous remark) at least $L_{i+1}$. In the first iteration $k$ that finds a goal, the goal returned has cost at most $L_k \le C^\*$, i.e., it is optimal.

**b.** With unit step costs the path costs are the depths, so the limits are $0, 1, 2, \ldots, d$ and the algorithm needs $d+1$ iterations, exactly as iterative deepening. On two 8-puzzle instances whose optimal solutions have 2 and 6 moves, my implementation does 3 and 7 iterations.

**c.** The limit grows only to the next distinct path cost, and with costs drawn from a continuous range almost all the path costs are distinct. In the worst case each iteration adds a single node, and the number of iterations is then the number of nodes of cost at most $C^\*$. Since such nodes have depth at most $C^\*/\epsilon$, this is $O(b^{1 + \lfloor C^\*/\epsilon \rfloor})$ iterations, each of which repeats all the previous ones.

**d.** A recursive implementation, with the aima-python `Node`:

```python
def iterative_lengthening_search(problem):
    limit = 0
    while True:
        discarded = math.inf

        def dfs(node):
            nonlocal discarded
            if problem.goal_test(node.state):
                return node
            for child in node.expand(problem):
                if child.path_cost > limit:
                    discarded = min(discarded, child.path_cost)
                else:
                    found = dfs(child)
                    if found:
                        return found
            return None

        found = dfs(Node(problem.initial))
        if found or discarded == math.inf:
            return found
        limit = discarded
```

On the two 8-puzzle instances of (b) it finds the same costs as uniform-cost search (2 and 6), with 12 and 367 node expansions against 6 and 56 of `uniform_cost_search`. The overhead is due to the repeated iterations and to the depth-first search of each iteration, which does not detect repeated states. On a TSP with 5 random cities in the unit square (the tree of partial tours from city 0 has 65 nodes) both algorithms find the optimal tour, of length 1.788. However, iterative lengthening needs 49 iterations and 1197 expansions against the 48 expansions of uniform-cost search, since the partial tours have (almost) all different costs and the limit therefore admits about one new node per iteration. Thus, iterative lengthening is a reasonable linear-space substitute for uniform-cost search only when the step costs take few distinct values (as in the 8-puzzle), and it is hopeless with real-valued costs.
