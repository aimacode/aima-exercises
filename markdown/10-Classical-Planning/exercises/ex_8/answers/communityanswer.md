**Problem.** In the Sussman anomaly, $C$ is on $A$, and $A$ and $B$ are on the table; the goal is the tower $A$ on $B$ on $C$. With the blocks-world schemas of the chapter:

$$Init(On(C, A) \land On(A, Table) \land On(B, Table) \land Clear(C) \land Clear(B) \land Block(A) \land Block(B) \land Block(C)),\qquad Goal(On(A, B) \land On(B, C)),$$

$$Action(Move(b, x, y),\ \textsc{Precond}: On(b, x) \land Clear(b) \land Clear(y) \land Block(b) \land Block(y) \land b \ne x \land b \ne y \land x \ne y,\ \textsc{Effect}: On(b, y) \land Clear(x) \land \lnot On(b, x) \land \lnot Clear(y)),$$

$$Action(MoveToTable(b, x),\ \textsc{Precond}: On(b, x) \land Clear(b) \land Block(b) \land b \ne x,\ \textsc{Effect}: On(b, Table) \land Clear(x) \land \lnot On(b, x)).$$

**Solution.** The shortest plan has three steps: $MoveToTable(C, A)$, $Move(B, Table, C)$, $Move(A, Table, B)$. Breadth-first forward search, a partial-order planner and GraphPlan all find it (aima-python's `breadth_first_graph_search` on `ForwardPlan`, `PartialOrderPlanner` and `Linearize`).

**Noninterleaved planning.** A noninterleaved planner cannot solve it with plans that are minimal for each subgoal. If it achieves $On(A, B)$ first ($MoveToTable(C, A)$, $Move(A, Table, B)$), then to achieve $On(B, C)$ it must clear $B$, i.e., move $A$ away again ($MoveToTable(A, B)$, $Move(B, Table, C)$), and the first subgoal is undone. If it achieves $On(B, C)$ first ($Move(B, Table, C)$), then $A$ is buried under $C$, which is now on top of $B$; to achieve $On(A, B)$ it must unstack $B$ and $C$ ($MoveToTable(B, C)$, $MoveToTable(C, A)$, $Move(A, Table, B)$), and the first subgoal is undone. In both orders the plan for the second subgoal destroys the first one. The shortest solution interleaves the steps of the two subplans: $MoveToTable(C, A)$, which belongs to the plan for $On(A, B)$, must come before $Move(B, Table, C)$, which belongs to the plan for $On(B, C)$, and $Move(A, Table, B)$ must come after it. (A noninterleaved planner could find it only if the plan for $On(B, C)$ were allowed to include the step $MoveToTable(C, A)$, which is irrelevant to that subgoal.)
