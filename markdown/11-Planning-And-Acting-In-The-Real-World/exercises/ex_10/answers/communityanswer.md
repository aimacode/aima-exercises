The two schemas differ only in whether the destination $y$ is the table, which is always clear, or a block, which stops being clear. A single schema with conditional effects (written $\textbf{when}\ condition: effect$) covers both cases, and the same holds for the origin $x$, which becomes clear only if it is a block:

$$Action(Move(b, x, y),\ \textsc{Precond}: On(b, x) \land Clear(b) \land (Clear(y) \lor y = Table) \land b \ne x \land b \ne y \land x \ne y,$$

$$\textsc{Effect}: On(b, y) \land \lnot On(b, x) \land (\textbf{when}\ x \ne Table: Clear(x)) \land (\textbf{when}\ y \ne Table: \lnot Clear(y))).$$

(If the domain asserts $Clear(Table)$ once and for all, the precondition can simply be $Clear(y)$.) A forward planner with this single schema finds plans of the same length as with $Move$ and $MoveToTable$; e.g., 3 steps for the Sussman anomaly ($C$ on $A$, goal $A$ on $B$ on $C$) and 2 steps for inverting a tower of two blocks ($A$ on $B$, goal $B$ on $A$).
