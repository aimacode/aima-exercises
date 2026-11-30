**a. False.** Depth-first search can be lucky: if the goal is the first leaf of the leftmost branch, DFS expands only the nodes on that path, while A* with an admissible but weak heuristic (e.g., $h = 0$, which makes it uniform-cost search) may expand many more nodes before reaching the goal.

**b. True.** An admissible heuristic must never overestimate the cost to reach the goal; since step costs are nonnegative, the cost to the goal is always at least 0. (It is a useless heuristic, but admissible.)

**c. False.** Continuous spaces are routinely discretized for search: occupancy grids, visibility graphs (as in Exercise 3.9), cell decompositions and probabilistic roadmaps of the configuration space, state lattices for car-like robots. A* and its variants (D*, Hybrid A*, Anytime Repairing A*) are among the most used planners in mobile robotics.

**d. True.** Completeness of breadth-first search depends only on the depth of the shallowest goal and a finite branching factor, not on the costs; BFS ignores costs altogether. (Zero costs affect optimality and uniform-cost search, not BFS's completeness.)

**e. False.** A rook can move from one end of a row to the other in a single move, while the Manhattan distance is 7; so Manhattan distance overestimates. An admissible heuristic is 0 if the rook is on B, 1 if A and B share a row or a column, and 2 otherwise.
