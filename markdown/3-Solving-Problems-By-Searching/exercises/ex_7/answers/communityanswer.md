In the efficient incremental formulation, a state is an arrangement of $k$ queens, one in each of the leftmost $k$ columns, with no two attacking each other, and an action places a queen in the leftmost empty column on a square that is not attacked.

**Lower bound on the branching factor.** A queen attacks at most 3 squares of any other column: one in its row and one on each of its two diagonals. When one places the queen in column $k+1$, the $k$ queens already placed attack at most $3k$ of its $n$ squares, so there are at least $n - 3k$ possible placements.

**Lower bound on the number of states.** Every sequence of choices gives a different state, so the number of states with $k$ queens is at least $\prod_{i=0}^{k-1} (n - 3i)$, and in particular the state space has at least

$$S = n\,(n-3)\,(n-6) \cdots \quad \text{(for all factors } n - 3i \ge 1\text{)}$$

states. Now compare $S^3$ with $n!$: write $n! = [n(n-1)(n-2)]\,[(n-3)(n-4)(n-5)] \cdots$ in groups of three consecutive factors; the group starting with $n - 3i$ is at most $(n-3i)^3$. Hence $n! \le S^3$, i.e., $S \ge \sqrt[3]{n!}$.

**Largest feasible $n$.** Suppose a fast program generates about $10^7$ states per second; then $10^{10}$ states take about 20 minutes and $10^{12}$ states about a day. The bound $\sqrt[3]{n!}$ is $6.7 \times 10^9$ for $n = 28$, $6.4 \times 10^{10}$ for $n = 30$ and $6.4 \times 10^{11}$ for $n = 32$, so the bound alone says that exhaustive exploration is infeasible beyond $n \approx 30$.

The bound is far from tight, though. Counting the actual states of this formulation for small $n$ gives:

| $n$ | 8 | 10 | 12 | 14 |
|---|---|---|---|---|
| states | 2057 | 35539 | 856189 | 27358553 |
| $\sqrt[3]{n!}$ | 34 | 154 | 782 | 4434 |

The count grows by a factor of about 6 from $n = 13$ to $n = 14$, and the factor itself grows slowly with $n$; extrapolating, the state space reaches about $10^{10}$ around $n = 17$ or $18$ and $10^{12}$ around $n = 19$ or $20$. So in practice exhaustive exploration is feasible up to $n \approx 18$ to $20$. (Finding a single solution is much easier: with backtracking and good variable ordering, or with min-conflicts local search, millions of queens can be handled.)
