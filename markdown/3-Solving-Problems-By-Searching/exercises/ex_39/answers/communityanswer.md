In the relaxed problem a move takes a tile from any square into the blank. Each misplaced tile must be moved at least once, and therefore the exact cost of the relaxed problem, Gaschnig's heuristic $h_G$, is at least $h_1$, the number of misplaced tiles; also, being the exact cost of a relaxation, it is admissible.

Gaschnig's heuristic is larger than $h_1$ when the permutation of the tiles has cycles that do not contain the blank, since such a cycle can be broken only by first moving the blank into it, which costs one extra move. For instance, for

$$\begin{array}{ccc} 1 & 5 & 6 \\ 4 & 2 & 3 \\ 7 & \_ & 8 \end{array}$$

(the goal has $1, 2, 3$ on the first row and the blank in the bottom-right corner), five tiles are misplaced, each by one square, so that $h_1 = h_2 = 5$. The tile 8 moves into the blank (1 move); the tiles 2 and 5, which occupy each other's goal squares, form a cycle that costs 3 moves (the blank enters it and the two tiles move), and so do 3 and 6. Hence $h_G = 1 + 3 + 3 = 7$, larger than both $h_1$ and $h_2$, while the optimal cost is 13. Of course, $h_G$ and $h_2$ are not comparable in general: on random states $h_2$ is often the larger, since a tile far from its goal square counts once in $h_G$ and several times in $h_2$.

Gaschnig's heuristic can be computed in time linear in the number of tiles by a greedy procedure, which solves the relaxed problem optimally: while the state is not the goal, if the blank is not in its goal square one moves into it the tile that belongs there, and otherwise any misplaced tile. Equivalently, $h_G$ is the number of misplaced tiles plus the number of cycles of the permutation that have length at least 2 and do not contain the blank.
