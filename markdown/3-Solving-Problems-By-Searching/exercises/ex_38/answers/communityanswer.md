A state is a partial tour that starts at city $s$ and is currently at city $c$, with $U$ the set of cities not yet visited. To complete it, the salesperson must travel from $c$ through all the cities of $U$ and back to $s$. As heuristic I take the cost of a minimum spanning tree (MST) of the set $\{c, s\} \cup U$.

**a.** The completion of the tour is a path that starts at $c$, visits every city of $U$ exactly once and ends at $s$: a Hamiltonian path of the set $\{c, s\} \cup U$. A path is a particular spanning tree (connected, acyclic, covering all the cities), so dropping the requirements that every city has at most two neighbors and that the tree is a path gives a relaxed problem: "connect all the cities of $\{c, s\} \cup U$ by a tree of minimum cost". Its optimal solution is the MST, and, as for every relaxation, its cost is a lower bound on the cost of the original problem, so the MST heuristic is admissible. (It is also consistent: if $c'$ is the next city, the MST of $\{c', s\} \cup U \setminus \{c'\}$ plus the edge $(c, c')$ is a spanning tree of $\{c, s\} \cup U$, so it costs at least the MST of that set.)

**b.** The straight-line distance heuristic estimates the cost of completing the tour as the distance $D(c, s)$ from the current city back to the start. The MST of $\{c, s\} \cup U$ is connected, so it contains a path from $c$ to $s$; by the triangle inequality the length of that path is at least $D(c, s)$, and the MST costs at least as much as any of its paths. So $h_{MST} \ge h_{SLD}$ for every state, i.e., the MST heuristic dominates. (If the link costs are the Euclidean distances, as in (c), this holds with $D$ equal to the link cost; if they are road distances, they are at least the straight-line distances, and the conclusion is the same.)

**c.** and **d.** For the MST I use Prim's algorithm, which runs in $O(k^2)$ time on $k$ cities with all pairwise links, the best one can do for a complete graph (Kruskal's algorithm, $O(k^2 \log k)$ here, is the alternative; aima-python's `TravelingSalesman` uses it).

```python
import math
import random
from aima.search import Problem, astar_search


def random_tsp(n, seed=None):
    """An instance with n cities at random points of the unit square."""
    rnd = random.Random(seed)
    return [(rnd.random(), rnd.random()) for _ in range(n)]


def mst_cost(points):
    """Prim's algorithm, O(k^2) for k points."""
    if len(points) < 2:
        return 0.0
    best = {p: math.dist(points[0], p) for p in points[1:]}
    total = 0.0
    while best:
        p = min(best, key=best.get)
        total += best.pop(p)
        for q in best:
            best[q] = min(best[q], math.dist(p, q))
    return total


class TSP(Problem):
    """State: (current city, frozenset of visited cities); the tour starts and
    ends at city 0. The path to the current city does not matter for the rest
    of the tour, so states that differ only in it are merged by graph search."""

    def __init__(self, cities):
        self.cities, self.n = cities, len(cities)
        super().__init__((0, frozenset([0])))

    def actions(self, state):
        here, visited = state
        if len(visited) == self.n:
            return [0] if here != 0 else []
        return [c for c in range(self.n) if c not in visited]

    def result(self, state, action):
        return action, state[1] | {action}

    def goal_test(self, state):
        return state[0] == 0 and len(state[1]) == self.n

    def path_cost(self, c, state1, action, state2):
        return c + math.dist(self.cities[state1[0]], self.cities[action])

    def h(self, node):
        here, visited = node.state
        if self.goal_test(node.state):
            return 0.0
        rest = {c for c in range(self.n) if c not in visited}
        return mst_cost([self.cities[c] for c in rest | {here, 0}])


problem = TSP(random_tsp(10, seed=1))
node = astar_search(problem)
print(node.path_cost, [state[0] for state in node.path_states()])
```

I compared A* with the MST heuristic, A* with the straight-line distance $D(c, s)$, and uniform-cost search ($h = 0$), on 10 random instances for each size. All three find the same optimal tours; the average numbers of nodes expanded are:

| cities | uniform-cost | A*, straight-line | A*, MST |
|---|---|---|---|
| 6 | 81 | 70 | 28 |
| 8 | 449 | 379 | 62 |
| 10 | 2304 | 1959 | 133 |
| 12 | 11263 | 9411 | 215 |
| 14 | | | 350 |

The straight-line heuristic is weak (it saves only about 15% of the expansions of uniform-cost search), while the MST heuristic reduces the expansions by a factor that grows from 3 at 6 cities to over 50 at 12 cities. The state space has $O(n\,2^n)$ states, so even with the MST heuristic exact A* is limited to a few tens of cities; beyond that one uses branch and bound with stronger bounds (e.g., the Held-Karp 1-tree bound) or local search (Chapter 4).
