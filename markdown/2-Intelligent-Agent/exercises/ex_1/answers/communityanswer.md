A rational agent chooses the action that maximizes the expected performance measure. If the measure only counts time steps $1,\dots,T$, the value of an action depends on how many counted steps remain after it, so two situations with the same environment state but different times can call for different actions.

A concrete example in the two-square vacuum world: each clean square earns one point at each time step $t \le T$, each move costs one point, and sucking is free. Suppose at time $t$ the agent is in $A$, $A$ is clean and $B$ is dirty.

- If it moves $Right$ at time $t$ and sucks at time $t+1$, square $B$ is clean at steps $t+1,\dots,T$, which gains $T-t$ points at the cost of $1$ point for the move: net gain $T-t-1$.
- If it does $NoOp$, it gains nothing and loses nothing.

So moving is better when $t < T-1$, while doing nothing is at least as good when $t \ge T-1$ (strictly better when $t \ge T$, since then no step that follows is counted). The state of the environment (location $A$, $A$ clean, $B$ dirty) is the same in both cases, yet the rational action differs: it depends on the time step. More generally, with a finite horizon the optimal policy is nonstationary, because "how much future is left" is part of what determines the value of an action.
