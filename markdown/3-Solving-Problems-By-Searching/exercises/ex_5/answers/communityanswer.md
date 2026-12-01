**a.** Let the map be a graph with cities $V$, roads $E$, and road lengths $d(i,j)$ for $(i,j) \in E$; let $N(i)$ be the neighbors of city $i$. I assume that on each turn both friends must move (the variant where a friend may also stay put is discussed in (c) and (d)).

- *States:* pairs $(i, j) \in V \times V$: friend 1 is in city $i$, friend 2 in city $j$.
- *Initial state:* $(i_0, j_0)$, the two home cities.
- *Actions:* in state $(i,j)$, the actions are the pairs $(i', j')$ with $i' \in N(i)$ and $j' \in N(j)$.
- *Transition model:* $Result((i,j), (i',j')) = (i', j')$.
- *Goal test:* $i = j$ (both in the same city).
- *Step cost:* the turn lasts until the slower friend arrives: $c((i,j),(i',j'),(i',j')) = \max(d(i,i'), d(j,j'))$.

**b.** Only (iii) $D(i,j)/2$ is admissible. In one turn friend 1 moves by at most $d(i,i')$ in straight line and friend 2 by at most $d(j,j')$, so the straight-line distance between them decreases by at most $d(i,i') + d(j,j') \le 2\max(d(i,i'), d(j,j'))$, i.e., twice the step cost. They meet when the distance is 0, so the total cost is at least $D(i,j)/2$. (i) is not admissible: if the two friends live at the ends of two roads of length $D/2$ leading to a common neighbor city, they meet in one turn of cost $D(i,j)/2 < D(i,j)$; (ii) is twice as large as (i), so it is not admissible either.

**c.** Yes (with the rule that both must move). The simplest example is a map with two cities and one road: the friends swap places at every turn and never meet. More generally, if the map is bipartite (no cycle of odd length) and the friends start on opposite sides, at every turn both change side, so they are always on opposite sides. (If a friend is allowed to stay put, every connected map has a solution: one waits while the other drives to him.)

**d.** Yes. Take a chain of four cities $A - B - C - D$ and a triangle $D - E - F$, and let the friends start in $D$ and $A$. Along the chain they are at odd distance, and as long as both move along the chain, their distance stays odd, so they cannot meet; the parity changes only if a friend goes around the triangle ($D, E, F$) and comes back to $D$ or $E$, i.e., visits a city twice. The quickest solution takes 3 turns: friend 1 goes around the triangle, $D, E, F, D$, while friend 2 goes $A, B, C, D$, and they meet in $D$, which friend 1 visits twice. An exhaustive search over this map confirms that every way for them to meet requires a repeated city. (If staying put is allowed, no repeated visits are needed: one friend can wait while the other follows a shortest path.)
