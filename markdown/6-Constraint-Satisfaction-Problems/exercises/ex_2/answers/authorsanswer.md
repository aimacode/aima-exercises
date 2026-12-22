**a.** Solution A: There is a variable corresponding to each of the $n^2$ positions on the board.

Solution B: There is a variable corresponding to each knight.

**b.** Solution A: Each variable can take one of two values, {occupied,vacant}

Solution B: Each variable's domain is the set of squares.

**c.** Solution A: every pair of squares separated by a knight's move is constrained, such that both cannot be occupied. Furthermore, the entire set of squares is constrained, such that the total number of occupied squares should be $k$.

Solution B: every pair of knights is constrained, such that no two knights can be on the same square or on squares separated by a knight's move. Solution B may be preferable because there is no global constraint, although Solution A has the smaller state space when $k$ is large.

**d.** Any solution must describe a *complete-state* formulation because we are using a local search algorithm. For simulated annealing, the successor function must completely connect the space; for random-restart, the goal state must be reachable by hillclimbing from some initial state. Two basic classes of solutions are:

Solution C: ensure no attacks at any time. Actions are to remove any knight, add a knight in any unattacked square, or move a knight to any unattacked square.

Solution D: allow attacks but try to get rid of them. Actions are to remove any knight, add a knight in any square, or move a knight to any square.

The objective function for Solution C is the number of knights; for Solution D it is the number of knights minus a penalty (greater than 1) for each pair of attacking knights, so that removing an attacking knight never makes things worse.
