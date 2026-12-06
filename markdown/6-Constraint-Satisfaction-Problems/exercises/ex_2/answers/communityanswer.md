**a.** One natural formulation has one variable per knight: $K_1, \ldots, K_k$. (An alternative is one Boolean variable per square, with a global constraint that exactly $k$ of them are true; see below.)

**b.** Each $K_i$ takes values in the set of squares $\{(r,c) : 1 \le r, c \le n\}$, i.e., $n^2$ values.

**c.** Every pair of knights $K_i, K_j$, $i \ne j$, is constrained: they must be on different squares, and not a knight's move apart:

$$K_i = (r_i, c_i),\ K_j = (r_j, c_j): \quad (r_i, c_i) \ne (r_j, c_j) \ \text{ and } \ \{|r_i - r_j|, |c_i - c_j|\} \ne \{1, 2\}.$$

The knights are interchangeable, so to avoid exploring the same placement $k!$ times one can add the symmetry-breaking constraints $K_1 < K_2 < \cdots < K_k$ in some order of the squares (e.g. row by row).

With one Boolean variable $X_{r,c}$ per square, the binary constraints are $\neg(X_{r,c} \wedge X_{r',c'})$ for every pair of squares a knight's move apart, plus the global constraint $\sum_{r,c} X_{r,c} = k$.

**d.** Use local search on sets of squares occupied by knights; a state is any set $S$ of squares (attacks allowed).
- **Actions:** add a knight on an empty square, remove a knight, or move a knight to another empty square.
- **Result:** the corresponding new set $S'$.
- **Objective** (to maximize): $f(S) = |S| - w \cdot \textit{attacks}(S)$, where $\textit{attacks}(S)$ is the number of attacking pairs in $S$ and $w > 1$ (e.g. $w = 2$), so that removing a knight that attacks someone never decreases $f$; the best states are then attack-free, and among them the ones with the most knights.

Hill climbing with random restarts, or simulated annealing, on $f$ finds large attack-free placements; whenever a state has attacks, removing the knight involved in the most attacks gives a legal placement at the end. For $n \ge 3$ the optimum is known to be $\lceil n^2/2 \rceil$ (all the squares of one color, since a knight always moves to a square of the other color; for $n=2$ all $4$ squares can be filled), which is a useful check on the local search.
