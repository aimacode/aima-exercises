**a.** An action sequence is a solution for belief state $b$ if performing it starting in any state $s\in b$ reaches a goal state. Since any state in a subset of $b$ is in $b$, the result is immediate.

Any action sequence which is *not* a solution for belief state $b$ is also not a solution for any superset; this is the contrapositive of what we've just proved. One cannot, in general, say anything about arbitrary supersets, as the action sequence need not lead to a goal on the states outside of $b$. One can say, for example, that if an action sequence solves a belief state $b$ and a belief state $b'$ then it solves the union belief state $b\cup b'$.

**b.** On expansion of a node, do not add to the frontier any child belief state which is a superset of a previously explored belief state.

**c.** If you keep a record of previously solved belief states, add a check to the start of OR-search to check whether the belief state passed in is a subset of a previously solved belief state, returning the previous solution in case it is.
