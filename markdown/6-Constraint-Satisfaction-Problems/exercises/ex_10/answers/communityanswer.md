**Generator.** The points are scattered uniformly in the unit square, and edges are added as described until no point can be connected to anything without crossing; this gives a maximal planar straight-line graph, i.e., a triangulation of the convex hull of the points.

```python
import random

def crosses(p1, p2, p3, p4):
    """Proper intersection of segments p1p2 and p3p4 (shared endpoints allowed)."""
    def orient(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    if len({p1, p2, p3, p4}) < 4:
        return False
    return (orient(p1, p2, p3) * orient(p1, p2, p4) < 0 and
            orient(p3, p4, p1) * orient(p3, p4, p2) < 0)

def random_map(n):
    pts = [(random.random(), random.random()) for _ in range(n)]
    neighbors = {i: set() for i in range(n)}
    edges, live = [], set(range(n))
    while live:
        x = random.choice(sorted(live))
        candidates = sorted((y for y in range(n) if y != x and y not in neighbors[x]),
                            key=lambda y: (pts[y][0] - pts[x][0]) ** 2 + (pts[y][1] - pts[x][1]) ** 2)
        for y in candidates:
            if not any(crosses(pts[x], pts[y], pts[a], pts[b]) for a, b in edges):
                neighbors[x].add(y); neighbors[y].add(x); edges.append((x, y))
                break
        else:
            live.discard(x)            # x cannot be connected to anything else
    return {i: sorted(v) for i, v in neighbors.items()}
```

The maps are then solved with aima-python (`MapColoringCSP`-style CSPs, `min_conflicts`, `backtracking_search` with `forward_checking` or MAC, with and without the MRV heuristic).

**Measure.** Instead of seconds, the table reports the average number of constraint checks (calls of the "different colors" test), which is proportional to the run time and does not depend on the machine or its load. Each run was stopped after $2 \cdot 10^6$ checks; for min-conflicts this budget corresponds to a few thousand steps on the largest maps. Each entry is the average over the same $10$ random maps, followed by the number of maps on which the algorithm *finished* (found a coloring, or proved that none exists); averages that include stopped runs are lower bounds.

| $n$ | $k$ | min-conflicts | BT | BT+FC | BT+MAC | BT+FC+MRV | BT+MAC+MRV |
|---|---|---|---|---|---|---|---|
| 10 | 3 | $9.1\cdot 10^5$ (2) | 984 (10) | 354 (10) | 434 (10) | 224 (10) | 344 (10) |
| 10 | 4 | 359 (10) | 103 (10) | 126 (10) | 322 (10) | 130 (10) | 356 (10) |
| 20 | 3 | $>2\cdot 10^6$ (0) | 22453 (10) | 3322 (10) | 1246 (10) | 310 (10) | 732 (10) |
| 20 | 4 | 2394 (10) | 8304 (10) | 1373 (10) | 1073 (10) | 303 (10) | 880 (10) |
| 50 | 3 | $>2\cdot 10^6$ (0) | $>2\cdot 10^6$ (0) | 558605 (10) | 14178 (10) | 403 (10) | 1028 (10) |
| 50 | 4 | 618872 (7) | 1694649 (2) | 716694 (8) | 8204 (10) | 894 (10) | 2658 (10) |
| 100 | 3 | $>2\cdot 10^6$ (0) | $>2\cdot 10^6$ (0) | 1777846 (2) | 40983 (10) | 405 (10) | 1155 (10) |
| 100 | 4 | 1630928 (2) | $>2\cdot 10^6$ (0) | $>2\cdot 10^6$ (0) | 688724 (7) | 5968 (10) | 52409 (10) |
| 200 | 3 | $>2\cdot 10^6$ (0) | $>2\cdot 10^6$ (0) | $>2\cdot 10^6$ (0) | 284121 (10) | 444 (10) | 1209 (10) |
| 200 | 4 | $>2\cdot 10^6$ (0) | $>2\cdot 10^6$ (0) | $>2\cdot 10^6$ (0) | 1810071 (1) | 1221516 (4) | 845137 (6) |

**Comments.**
- **Three colors are almost never enough.** Apart from $2$ of the $10$ maps with $n=10$, no map was 3-colorable. This is not an accident of the sample: the maps are triangulations, so every interior point together with its neighbors forms a wheel, and a wheel with an odd number of spokes needs $4$ colors. As soon as one interior point has odd degree, which is almost certain for $n \ge 20$, the map is not 3-colorable. With $k=3$ the task is therefore to *prove* unsatisfiability, which min-conflicts cannot do at all (it just runs until its budget is exhausted), and the comparison among the backtracking variants is a comparison of how fast they detect a contradiction. Moreover, in a triangulation coloring one triangle forces the colors of all the adjacent triangles, so good propagation finds the contradiction after very few assignments: MRV with forward checking needs about $400$ checks whatever $n$, while plain backtracking, which assigns the variables in an arbitrary order and discovers the contradiction only when it is far from its cause, gives up already at $n = 50$.
- **Four colors** always suffice (the four-color theorem), but with $4$ colors the maps are large, tightly constrained problems. Plain backtracking and forward checking with a static order run out of budget from $n = 50$ to $100$ on. MAC alone helps a lot; MRV helps even more, since it keeps coloring regions next to the already colored ones, where the choices are forced. The best variants solve every map up to $n=100$ in a few thousand to a few tens of thousands of checks, and start to struggle at $n=200$.
- **MAC versus forward checking.** MAC usually makes fewer assignments (with a static order, far fewer), but each assignment costs more checks; with MRV, forward checking is usually cheaper in checks on these maps, because the propagation that matters (a region with only one color left) is already done by forward checking plus MRV.
- **Min-conflicts** does well on small 4-colorable maps but poorly on the larger ones. These maps are dense with triangles and have few solutions relative to their size, so the local minima of the number of conflicts are deep; this is the opposite of the $n$-queens situation, where solutions are dense and min-conflicts excels. Each step of the aima-python implementation also recomputes the list of conflicted variables, which costs $O(n)$ checks, so the fixed budget allows fewer steps as $n$ grows.

With MRV, either inference method decided every map up to $n = 100$ for both values of $k$; at $n = 200$ the 3-color maps are still easy, while the 4-color ones start to exceed the budget.
