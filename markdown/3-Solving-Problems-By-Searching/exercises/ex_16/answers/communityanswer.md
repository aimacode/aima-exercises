The algorithm is GRAPH-SEARCH (Figure 3.7), and the separation property (Figure 3.8) says: the frontier separates the explored region from the unexplored region, i.e., every path from the initial state to a state that is neither explored nor in the frontier passes through some state in the frontier.

It is convenient to prove first a stronger invariant, which holds before and after every iteration of the loop:

(I1) the initial state is in the frontier or in the explored set;
(I2) every successor of an explored state is in the explored set or in the frontier.

*Base.* At the start the frontier contains only the initial state and the explored set is empty, so (I1) holds and (I2) holds vacuously.

*Step.* An iteration removes a node $n$ from the frontier, adds its state to the explored set, and adds to the frontier each child whose state is neither in the frontier nor in the explored set. (I1): the only state that leaves the frontier, $n$, moves to the explored set, so the initial state remains in one of the two. (I2): for the newly explored state $n$, every successor is now in the explored set or in the frontier (it was there already, or it has just been added). For a state explored earlier, its successors were in the explored set or in the frontier before the iteration; the only state that left the frontier is $n$, which is now explored. So (I2) still holds. (If the algorithm stops because $n$ is a goal, there is nothing more to prove.)

*Separation.* Let $s_0, s_1, \dots, s_k$ be a path from the initial state $s_0$ to an unexplored state $s_k$ (not explored, not in the frontier). Let $s_i$ be the first state on the path that is not explored; it exists because $s_k$ is not explored. If $i = 0$, $s_0$ is in the frontier by (I1). If $i > 0$, $s_{i-1}$ is explored and $s_i$ is its successor, so $s_i$ is in the frontier by (I2), since it is not explored. Either way, the path passes through a frontier state. $\blacksquare$

**An algorithm that violates the property.** Beam search, which keeps only the $k$ best nodes of the frontier and discards the others: a discarded node is neither explored nor in the frontier, so (I2) fails, and a path from the initial state through the discarded node to the region beyond it contains no frontier state. Another example is a graph search that adds a state to the explored set when it is generated, but drops some of the generated nodes (e.g., to save memory). Algorithms that violate the property can miss solutions: parts of the state space become unreachable for the search.
