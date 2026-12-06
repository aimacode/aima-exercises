**Consistent implies admissible.** A heuristic $h$ is consistent if $h(G) = 0$ for every goal $G$ and $h(n) \le c(n, a, n') + h(n')$ for every node $n$ and every successor $n'$ obtained by action $a$. Let $h^*(n)$ be the cost of an optimal path from $n$ to a goal. If no goal is reachable from $n$, $h^*(n) = \infty$ and there is nothing to prove. Otherwise, let $n = n_0, n_1, \dots, n_k = G$ be an optimal path. I prove $h(n_i) \le h^*(n_i)$ by induction on $k - i$, the number of steps to the goal along this path.

- *Base* ($i = k$): $h(n_k) = h(G) = 0 = h^*(G)$.
- *Step:* assume $h(n_{i+1}) \le h^*(n_{i+1})$. By consistency,

$$h(n_i) \le c(n_i, a_i, n_{i+1}) + h(n_{i+1}) \le c(n_i, a_i, n_{i+1}) + h^*(n_{i+1}) = h^*(n_i),$$

where the last equality holds because a suffix of an optimal path is optimal.

So $h(n) \le h^*(n)$ for every $n$: $h$ is admissible.

**An admissible heuristic that is not consistent.** Take three states $S \to A \to G$, each step of cost 1, with $G$ the goal, and set $h(S) = 2$, $h(A) = 0$, $h(G) = 0$. It is admissible: $h(S) = 2 = h^*(S)$, $h(A) = 0 \le 1 = h^*(A)$, $h(G) = 0$. It is not consistent: $h(S) = 2 > c(S, A) + h(A) = 1$. Along the path, $f = g + h$ decreases from $f(S) = 2$ to $f(A) = 1$, which consistent heuristics never allow.

A natural example of the same phenomenon: the maximum of two consistent heuristics is consistent, but a heuristic chosen at random between two admissible heuristics at each node (or a pattern database looked up with random symmetries) is admissible and, in general, not consistent.
