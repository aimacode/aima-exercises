**a.** State space: States are all possible city pairs $(i,j)$. The map is *not* the state space.

Successor function: The successors of $(i,j)$ are all pairs $(x,y)$ such that $Adjacent(x,i)$ and $Adjacent(y,j)$.

Goal: Be at $(i,i)$ for some $i$.

Step cost function: The cost to go from $(i,j)$ to $(x,y)$ is $\max(d(i,x),d(j,y))$.

**b.** In the best case, the friends head straight for each other in steps of equal size, reducing their separation by twice the time cost on each step. Hence (iii) is admissible.

**c.** Yes: e.g., a map with two nodes connected by one link. The two friends will swap places forever. The same will happen on any chain if they start an odd number of steps apart. (One can see this best on the graph that represents the state space, which has two disjoint sets of nodes.) The same even holds for a grid of any size or shape, because every move changes the Manhattan distance between the two friends by 0 or 2.

**d.** Yes: take any of the unsolvable maps from part (c) and add a self-loop to any one of the nodes. If the friends start an odd number of steps apart, a move in which one of the friends takes the self-loop changes the distance by 1, rendering the problem solvable. If the self-loop is not taken, the argument from (c) applies and no solution is possible.
