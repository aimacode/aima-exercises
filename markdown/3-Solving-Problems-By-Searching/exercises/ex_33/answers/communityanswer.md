I read the hop rule as follows: a vehicle that is next to a vehicle staying put may jump over it, landing on the square just beyond (two squares away in a straight line); each staying vehicle can be jumped by at most one vehicle in a time step, and two adjacent vehicles cannot swap squares (they would pass through each other).

**a.** A state assigns a distinct square to each of the $n$ (distinguishable) vehicles, so there are

$$n^2 (n^2 - 1) \cdots (n^2 - n + 1) = \frac{(n^2)!}{(n^2 - n)!}$$

states.

**b.** Each vehicle has 5 choices (four moves or stay), so a joint action is one of at most $5^n$ combinations; hops add at most 4 more options for a vehicle that is next to a stationary one, so there are at most $9^n$ combinations. Many of them are illegal (two vehicles on the same square, moves off the grid), but the branching factor remains exponential in $n$, roughly $5^n$ in the middle of the grid.

**c.** Alone on the grid, a vehicle cannot hop, and each move changes one coordinate by 1, so the Manhattan distance to its goal is admissible:

$$h_i = |x_i - (n - i + 1)| + |y_i - n|.$$

**d.** In the full problem all vehicles move in parallel, and a vehicle can cover 2 squares in one step by hopping, so a vehicle can reach its goal in fewer than $h_i$ steps.

- (i) $\sum_i h_i$ is **not admissible**: the cost of a solution is the number of time steps, and in one step all the vehicles move. E.g., with $n = 2$, if each vehicle is one step from its goal, $\sum_i h_i = 2$ but one step suffices.
- (ii) $\max_i h_i$ would be admissible without hops (every vehicle needs at least $h_i$ steps), but **with hops it is not**. Example with $n = 3$: vehicle 2 is already on its goal $(2,3)$, vehicle 1 is at $(1,3)$ with goal $(3,3)$, and vehicle 3 is at $(1,2)$ with goal $(1,3)$. In one step vehicle 2 stays, vehicle 1 hops over it to $(3,3)$ and vehicle 3 moves up into $(1,3)$: the true cost is 1, but $\max_i h_i = h_1 = 2$. An exhaustive search over all 504 states for $n = 3$ finds 126 states where $\max_i h_i$ overestimates (130 if swaps are allowed).
- (iii) $\min_i h_i$ is **admissible**. Suppose a solution takes $T$ steps, and let vehicle $i$ make $m_i$ moves, $j_i$ hops and $s_i$ stays, with $m_i + j_i + s_i = T$. Each move reduces its Manhattan distance by at most 1 and each hop by at most 2, so $h_i \le m_i + 2 j_i = T - s_i + j_i$. Every hop needs a different stationary vehicle in that step, so $\sum_i j_i \le \sum_i s_i$. Summing, $\sum_i h_i \le nT$, hence $\min_i h_i \le \frac{1}{n}\sum_i h_i \le T$.

The argument in (iii) also shows that the average $\frac{1}{n}\sum_i h_i$ is admissible (and it dominates $\min_i h_i$), as is $\max_i \lceil h_i / 2 \rceil$, since a vehicle cannot cover more than 2 squares in a step.
