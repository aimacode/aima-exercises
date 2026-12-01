As in the path-planning exercise, the states are the start, the goal and the vertices of the polygons, an action moves the robot in a straight line to any vertex visible from the current point, and hill climbing minimizes the straight-line distance $h$ to the goal.

**a.** On the scene of the figure the agent does not get stuck. Running steepest-descent hill climbing on the coordinates of the figure, from $S$ it moves to the leftmost vertex of the pentagon, then to its top vertex, to the top-left corner of the quadrilateral above the triangles, to the top vertex of the thin quadrilateral at the right, and then to $G$. Every move decreases $h$; the path is about $14\%$ longer than the shortest one (about $3816$ against $3344$ in the units of the figure).

It *is* possible to get stuck with convex obstacles, though. Put $S=(0,0)$, $G=(0,10)$ and a single thin rectangular wall from $(-20,1)$ to $(20,1)$. The only vertices visible from $S$ are the ends of the wall, at distance about $\sqrt{20^2+9^2}\approx 21.9$ from $G$, which is more than $h(S)=10$: $S$ is a local minimum. Convexity does not help because the only way around an obstacle is through its vertices, and these can all be farther from the goal than the current point.

**b.** Take $S=(0,0)$, $G=(0,10)$ and a cup-shaped (nonconvex) obstacle opening towards $S$, with vertices $(-5,1)$, $(-5,6)$, $(5,6)$, $(5,1)$, $(4,1)$, $(4,5)$, $(-4,5)$, $(-4,1)$. From $S$ the best visible vertex is an inner corner, e.g. $(4,5)$, with $h=\sqrt{41}\approx 6.4$. From there only the vertices inside the cup are visible, and all of them are at least as far from $G$, so the agent is stuck at the bottom of the cup, although $G$ is reachable by going around the outside.

**c.** Look ahead $k$ steps, take the first step of the path that leads to the best state, and repeat:

```python
def depth_k_hill_climbing(problem, k):
    """Hill climbing with a depth-k lookahead: problem.value(s) is to be
    maximized (e.g. minus the straight-line distance to the goal)."""

    def best_value(state, depth):
        # best value of a state reachable from `state` in at most `depth` steps
        if depth == 0 or problem.goal_test(state):
            return problem.value(state)
        return max([problem.value(state)] +
                   [best_value(problem.result(state, a), depth - 1)
                    for a in problem.actions(state)])

    current = problem.initial
    while not problem.goal_test(current):
        value, action = max(((best_value(problem.result(current, a), k - 1), a)
                             for a in problem.actions(current)),
                            key=lambda t: t[0])
        if value <= problem.value(current):
            break  # no path of length <= k improves: local minimum
        current = problem.result(current, action)
    return current
```

The lookahead costs $O(b^k)$ per step, $b$ being the number of visible vertices.

**d.** Not a single $k$ for all environments. For any $k$ one can build a nonconvex obstacle (e.g. a spiral-shaped corridor, or a cup with many nested folds) from which every escape route needs more than $k$ moves through vertices that are all farther from the goal; within $k$ steps the agent sees nothing better and stays stuck. For a *given* environment with $V$ vertices, however, $k \ge V+1$ suffices, since a simple path from any state to the goal visits each of the $V$ vertices at most once and has therefore at most $V+1$ moves; the lookahead then always sees the goal and never stops before reaching it (at an exponential cost).

**e.** LRTA\* stores an estimate $H(s)$, initially $h(s)$, and after each move updates $H(s) \leftarrow \min_a [c(s,a,s') + H(s')]$. At the bottom of the cup every neighbor $s'$ has $c(s,a,s') + H(s') > H(s)$, so the update raises $H(s)$; the agent moves to the most promising neighbor, whose estimate is raised in turn when it proves no better, and so on. The estimates inside the cup keep growing (the depression "fills up") until the cost of getting out around the rim looks cheaper than staying inside, and then the agent leaves. Since each update raises an estimate by a positive amount and the state space is finite, this happens after finitely many steps, and LRTA\* reaches the goal in any finite, safely explorable environment.
