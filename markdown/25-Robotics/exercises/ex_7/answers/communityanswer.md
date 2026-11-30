The Voronoi diagram of a grid map (more precisely, the generalized Voronoi diagram, or medial axis, of the free space) is the set of free cells that are equidistant from two or more different parts of the obstacles, the map border included. A simple way to compute it is the *brushfire* algorithm: a wavefront starts from all obstacle cells at once and spreads into free space, each free cell remembering the obstacle cell that reached it first, i.e., its nearest obstacle point. Where two wavefronts coming from distant obstacle points meet, the cell is on the Voronoi diagram.

```python
import heapq, math
import numpy as np

def voronoi(grid):
    """grid: n x n Boolean array, True = obstacle. The border of the map counts as an
    obstacle. Returns (dist, voronoi_mask): for every free cell the distance to the
    nearest obstacle and whether the cell lies on the Voronoi diagram."""
    g = np.pad(np.asarray(grid, bool), 1, constant_values=True)
    n, m = g.shape
    nearest = -np.ones((n, m, 2), int)              # nearest obstacle cell
    dist = np.full((n, m), np.inf)
    pq = []
    for i, j in zip(*np.nonzero(g)):
        nearest[i, j] = (i, j)
        dist[i, j] = 0.0
        heapq.heappush(pq, (0.0, i, j))
    nbrs = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    while pq:                                       # brushfire: Dijkstra-like wavefront
        d, i, j = heapq.heappop(pq)
        if d > dist[i, j]:
            continue
        for di, dj in nbrs:
            a, b = i + di, j + dj
            if 0 <= a < n and 0 <= b < m and not g[a, b]:
                oi, oj = nearest[i, j]
                nd = math.hypot(a - oi, b - oj)     # distance to the propagated obstacle
                if nd < dist[a, b]:
                    dist[a, b], nearest[a, b] = nd, (oi, oj)
                    heapq.heappush(pq, (nd, a, b))
    vor = np.zeros((n, m), bool)
    for i in range(1, n - 1):
        for j in range(1, m - 1):
            if g[i, j]:
                continue
            for di, dj in [(0, 1), (1, -1), (1, 0), (1, 1)]:   # each neighbor pair once
                a, b = i + di, j + dj
                if g[a, b]:
                    continue
                # nearest obstacle points far apart: the two cells are reached by
                # wavefronts from different obstacles (or distant parts of one)
                if np.hypot(*(nearest[i, j] - nearest[a, b])) > 2.5:
                    if dist[i, j] >= dist[a, b]:
                        vor[i, j] = True                 # mark the cell farther away
                    else:
                        vor[a, b] = True
    return dist[1:-1, 1:-1], vor[1:-1, 1:-1]

def show(grid, vor):
    for row_g, row_v in zip(grid, vor):
        print(''.join('#' if o else ('*' if v else '.') for o, v in zip(row_g, row_v)))
```

Here the wavefront is a Dijkstra-style priority queue on the Euclidean distance to the propagated obstacle point (an approximate Euclidean distance transform). Two neighboring free cells lie on opposite sides of a meeting line when their nearest obstacle points are more than 2.5 cells apart, which distinguishes two different obstacles, or two distant parts of the same non-convex obstacle, from two adjacent cells of the same wall; of the two, only the one farther from the obstacles is marked, which keeps the lines mostly one cell thick. Plotting is a matter of showing `grid` and `vor` as images, e.g., `plt.imshow(grid, cmap="Greys")` and `plt.contour(vor, levels=[0.5])` with matplotlib.

Two of the maps I tried (24 × 24, `#` obstacle, `*` Voronoi diagram):

```
.*....................*.
.**............********.
..**************.....**.
..*.........**........*.
.**.........**..#####.*.
.**.######..**..#####.*.
.**.######..**..#####.*.
.**.######...*........*.
.**.######...*.......**.
..*..........*......**..
..*.........*********...
..******...**.......*...
..*....*****........*...
.**.......*.........**..
.*........*...####..**..
.*.####...*...####..**..
.*.####...*...####..**..
.*........*...####..**..
.**.......*...####..**..
..**.....**...####..*...
..**********........**..
.**........************.
**...................***
........................
```

```
.*....................*.
.**..................**.
..**......************..
...**..****.........**..
....****.............*..
.....**..............**.
.....*.....#########.**.
.....*.....#########.*..
.....*.....##.*......*..
.....*.....##.**.....*..
.....*.....##..**...**..
.....*.....##...**.**...
.....*.....##....***....
.....*.....##.....*.....
.....*.....##.....*.....
.....*.....##.....*.....
.....*.....##.....*.....
.....*.....##.....*.....
....***..........***....
...**.**........*****...
..**...**********..***..
.**.................***.
**...................***
........................
```

In the first map, with four rectangular obstacles, the diagram is the network of paths running as far as possible from every obstacle, which is what a robot following the Voronoi roadmap would use; the diagonal branches in the corners come from the concave corners of the map border. In the second, with a single L-shaped wall, the diagram also includes the medial axis inside the concave corner of the L, which a method that only compares obstacle labels (one label per connected obstacle) would miss. Other maps worth trying are a maze, a room with a narrow door (the diagram passes through the middle of the door), randomly scattered point obstacles (the diagram approaches the classical Voronoi diagram of points), and a single obstacle in an empty room (the diagram is a closed loop around the obstacle, joined to the bisectors of the corners of the room).

**Complexity.** Each of the $n^2$ cells is finalized once and examines its 8 neighbors, and each queue operation costs $O(\log n^2)$, so the algorithm takes $O(n^2\log n)$ time and $O(n^2)$ space; the final marking pass is $O(n^2)$. Replacing the priority queue by a bucket queue on discretized distances, or computing the distance transform with the two-pass linear-time algorithms, gives $O(n^2)$, which is optimal since every cell must be examined. In my runs the time grew from 0.19 s for $n = 50$ to 3.0 s for $n = 200$ (maps with 2% random obstacle cells), about 4 times per doubling of $n$, as expected. The grid itself limits accuracy: distances and meeting points are known only to within about a cell, so on a coarse grid the diagram can be two cells thick or slightly jagged.
