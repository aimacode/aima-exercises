The goal $\exists\,x\ \mathit{At}(P_1, x) \land \mathit{At}(P_2, x)$ over a finite set of locations $L_1, \ldots, L_k$ is the disjunction $\bigvee_{j} \bigl(\mathit{At}(P_1, L_j) \land \mathit{At}(P_2, L_j)\bigr)$, and planning graphs handle only conjunctions of literals as goals. A disjunctive goal can be encoded by adding a new proposition $\mathit{Done}$ and, for each location $L_j$, a ground action

$$
\mathit{Action}(\mathit{Finish}(L_j),\ \textsc{Precond}: \mathit{At}(P_1, L_j) \land \mathit{At}(P_2, L_j),\ \textsc{Effect}: \mathit{Done}),
$$

and by taking $\mathit{Done}$ as the goal (with zero cost for the new actions if costs matter). The planning graph is then built as usual: $\mathit{Done}$ appears at the first level after some pair $\mathit{At}(P_1,L_j)$, $\mathit{At}(P_2,L_j)$ appears without mutex, so that its level is the minimum over the locations, which is the natural heuristic estimate of the disjunctive goal, and GRAPHPLAN extracts a plan in which the last step is one of the $\mathit{Finish}$ actions (to be dropped from the plan). An alternative is to build one planning graph for each of the $k$ ground goals and take the best plan or the minimum level, which costs $k$ times as much.
