The belief state space is shown in the figure below (from $\{1,3,5,7\}$ only the two outer belief states, $\{1,3,5,7\}$ and $\{2,4,6,8\}$, are reachable). No solution is possible because no path leads to a belief state all of whose elements satisfy the goal. If the problem is fully observable, the agent reaches a goal state by executing a sequence such that $Suck$ is performed only in a dirty square. This ensures deterministic behavior and every state is obviously solvable.

![vacuum-murphy-figure](https://aimacode.github.io/aima-exercises/figures/vacuum-murphy.svg)

*The belief state space for the sensorless vacuum world under Murphy's law.*
