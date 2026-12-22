Hillclimbing is surprisingly effective at finding reasonable if not optimal paths for very little computational cost, and seldom fails in two dimensions.

**a.** It is possible (see part (a) of the figure below) but very unlikely&mdash;the obstacle has to have an unusual shape and be positioned correctly with respect to the goal.

**b.** With nonconvex obstacles, getting stuck is much more likely to be a problem (see part (b) of the figure below).

**c.** Notice that this is just depth-limited search, where you choose a step along the best path even if it is not a solution.

**d.** Set $k$ to the total number of vertices in the environment plus one and you can always escape, since a simple path to the goal visits each vertex at most once and the lookahead then always reaches the goal. No smaller bound that depends only on the shape of single polygons works: several obstacles can together form a trap whose way out goes through arbitrarily many vertices that are all farther from the goal.

**e.** LRTA\* always makes a move, but may move back if the old state looks better than the new state. But then the old state is penalized for the cost of the trip, so eventually the local minimum fills up and the agent escapes.

![stuck-figure](https://aimacode.github.io/aima-exercises/figures/stuck.svg)

*(a) Getting stuck with a convex obstacle. (b) Getting stuck with a nonconvex obstacle.*
