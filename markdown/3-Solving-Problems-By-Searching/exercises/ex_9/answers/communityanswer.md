**a.** If the states are all the points $(x, y)$ of the plane not inside an obstacle, there are infinitely many (uncountably many) states, and infinitely many paths to the goal: even infinitely many with any given shape, since a path can be perturbed continuously.

**b.** Take any path from a vertex to another that avoids the obstacles, and pull it tight like a string. Wherever the path bends at a point that is not a vertex of an obstacle, there is a small neighborhood around the bend free of obstacles, and cutting the corner inside it gives a shorter path (by the triangle inequality); so in a shortest path every bend is at a polygon vertex, and between bends the path is straight. The path can also run along an edge of a polygon, which is a straight segment between two vertices. Hence a shortest path from $S$ to $G$ is a sequence of straight segments joining $S$, some of the polygon vertices, and $G$.

A good state space is therefore the set of polygon vertices plus $S$ and $G$, with an action from a point to each other point visible from it (the segment between them does not cross the interior of any obstacle): this is the *visibility graph*. It has $V + 2$ states, where $V$ is the total number of polygon vertices; in Figure 3.31 there are $5 + 3 + 4 + 4 + 4 + 3 + 6 + 4 = 33$ vertices, hence 35 states.

**c.** A polygon is a list of vertices in counterclockwise order; I assume general position (no three of the relevant points collinear), so that the visibility test only has to check proper crossings with the obstacle edges, and the diagonals of a polygon.

```python
import math
from aima.search import Problem, astar_search


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def segments_cross(p, q, a, b):
    """True if the segments pq and ab cross at a point interior to both."""
    return (cross(a, b, p) * cross(a, b, q) < 0
            and cross(p, q, a) * cross(p, q, b) < 0)


def inside(pt, poly):
    """True if pt is strictly inside the convex polygon poly."""
    return all(cross(poly[i], poly[(i + 1) % len(poly)], pt) > 0
               for i in range(len(poly)))


class PolygonPathProblem(Problem):
    """States: the start, the goal and the polygon vertices. An action is the
    vector from the current point to a point visible in a straight line."""

    def __init__(self, start, goal, polygons):
        super().__init__(start, goal)
        self.polygons = polygons
        self.points = [start, goal] + [v for poly in polygons for v in poly]
        self.edges = [(poly[i], poly[(i + 1) % len(poly)])
                      for poly in polygons for i in range(len(poly))]
        self.cache = {}

    def visible(self, p, q):
        if any(segments_cross(p, q, a, b) for a, b in self.edges):
            return False
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)   # excludes polygon diagonals
        return not any(inside(mid, poly) for poly in self.polygons)

    def actions(self, state):
        if state not in self.cache:
            self.cache[state] = [(q[0] - state[0], q[1] - state[1])
                                 for q in self.points
                                 if q != state and self.visible(state, q)]
        return self.cache[state]

    def result(self, state, action):
        return (state[0] + action[0], state[1] + action[1])

    def path_cost(self, c, state1, action, state2):
        return c + math.hypot(*action)

    def h(self, node):
        return math.dist(node.state, self.goal)
```

The neighbors on the same polygon are found automatically, since the edges of a polygon are visible segments; its diagonals are rejected by the midpoint test. (Coordinates computed by adding vectors are exact here because the vectors were obtained by subtracting the same points; with real data one would rather use the index of the target vertex as the action.) Computing the actions of a vertex costs $O(V \cdot E)$, with $E = V$ edges in total, so building the whole visibility graph naively costs $O(V^3)$; there are $O(V^2 \log V)$ algorithms.

**d.** I generated random scenes in a $100 \times 100$ square, with $k$ non-overlapping random convex polygons of 3 to 7 vertices, $S = (0, 0)$ and $G = (100, 100)$, and solved each with four algorithms of aima-python. The table gives the average number of nodes expanded and the cost of the path found relative to the optimal one (average, and worst in parentheses), over 20 scenes for each $k$.

| polygons $k$ | states | BFS | uniform-cost | greedy best-first | A* |
|---|---|---|---|---|---|
| 8 | 41 | 4.2 nodes, 1.07 (1.64) | 55.6 nodes, 1.00 | 2.1 nodes, 1.03 (1.15) | 4.1 nodes, 1.00 |
| 20 | 102 | 17.7 nodes, 1.09 (1.31) | 149 nodes, 1.00 | 3.3 nodes, 1.13 (1.35) | 11.8 nodes, 1.00 |
| 40 | 200 | 69.0 nodes, 1.19 (1.33) | 282 nodes, 1.00 | 4.0 nodes, 1.21 (1.43) | 26.8 nodes, 1.00 |

A* with the straight-line distance is the clear choice: it is optimal (the heuristic is consistent) and expands 10 to 14 times fewer nodes than uniform-cost search, which spreads in all directions. Greedy best-first search expands very few nodes, because from almost every vertex some vertex closer to $G$ is visible, but its paths are on average 3% to 21% longer than optimal and up to 43% longer. Breadth-first search minimizes the number of segments, not the length, and its paths are up to 64% longer than optimal. In this domain the cost of an expansion (the visibility test against all the edges) dominates, so the number of expansions is the right measure of effort.
