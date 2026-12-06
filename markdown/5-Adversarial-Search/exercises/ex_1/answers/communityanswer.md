With the oracle the opponent becomes part of a deterministic environment, and the game becomes an ordinary search problem for MAX:

- **States:** the game states in which it is MAX's turn (plus the terminal states).
- **Initial state:** the initial position of the game (if the opponent moves first, the state $\textsc{Result}(s_0, OM(s_0))$).
- **Actions:** $\textsc{Actions}(s)$, MAX's legal moves.
- **Transition model:** MAX's move followed by the predicted reply,

$$\textsc{Result}'(s,a) = \begin{cases} s' & \text{if } s' = \textsc{Result}(s,a) \text{ is terminal},\\ \textsc{Result}(s', OM(s')) & \text{otherwise.}\end{cases}$$

- **Goal test:** $\textsc{Terminal-Test}$.
- **Objective:** there is no step cost; the quality of a path is the utility $\textsc{Utility}(s,\textit{MAX})$ of the terminal state where it ends, to be maximized.

**Algorithm.** The optimal move is the first action of a path to a terminal state of maximum utility. Since the tree has only MAX nodes, this is a depth-first search that backs up the maximum of the utilities of the leaves (minimax with the MIN nodes replaced by the single oracle move), and returns the action that leads to the best one:

$$V(s) = \textsc{Utility}(s) \text{ if } s \text{ is terminal}, \qquad V(s) = \max_a V(\textsc{Result}'(s,a)) \text{ otherwise}.$$

If the utilities are just win/lose (or the maximum possible utility is known), the search can stop as soon as a terminal state with the maximum utility is found, which turns it into a plain goal-directed search where any complete algorithm (e.g. iterative deepening, or A\* with path length as cost to find the shortest win) can be used. Since the depth of the search is that of the game, in practice one still has to cut off the search and use an evaluation function, exactly as for minimax; the gain is that each pair of moves multiplies the size of the tree by $b$ (MAX's choices) instead of $b^2$. If the opponent is not optimal and the oracle predicts its actual moves, this strategy does at least as well as minimax and often better.
