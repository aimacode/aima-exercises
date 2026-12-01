Let the tape have cells $c_1, \ldots, c_n$, let $\Sigma$ be the set of symbols and $Q$ the set of states of the machine, with accept state $q_A$. The objects of the planning problem are the cells, the symbols and the states, and we use the fluents $\mathit{HeadAt}(c)$, $\mathit{Contains}(c, \sigma)$ and $\mathit{State}(q)$, and the static predicate $\mathit{Next}(c, c')$ (cell $c'$ is immediately to the right of $c$).

For each entry of the program that allows, in state $q$ and reading symbol $\sigma$, the action of writing $\sigma'$, going to state $q'$ and moving the head to the right, we write the schema

$$
\begin{aligned}
&\mathit{Action}(\mathit{Step}_{q,\sigma,\sigma',q',R}(c, c'),\\
&\quad \textsc{Precond}: \mathit{State}(q) \land \mathit{HeadAt}(c) \land \mathit{Contains}(c, \sigma) \land \mathit{Next}(c, c')\\
&\quad \textsc{Effect}: \lnot\mathit{State}(q) \land \mathit{State}(q') \land \lnot\mathit{Contains}(c,\sigma) \land \mathit{Contains}(c,\sigma') \land \lnot\mathit{HeadAt}(c) \land \mathit{HeadAt}(c')),
\end{aligned}
$$

and similarly with $\mathit{Next}(c', c)$ for a move to the left, and with a single cell argument and no change of $\mathit{HeadAt}$ when the head does not move. When $q = q'$ or $\sigma = \sigma'$ the corresponding pair of literals is omitted from the effect (in PDDL the add list is applied after the delete list, so keeping it would be harmless as well). Moves beyond the ends of the tape are impossible, since there is no $\mathit{Next}$ fact for them.

The initial state contains $\mathit{State}(q_0)$, $\mathit{HeadAt}(c_h)$ for the initial head position, $\mathit{Contains}(c_i, \sigma_i)$ for the initial content of every cell, and the $\mathit{Next}$ facts; the goal is $\mathit{State}(q_A)$. A plan is a sequence of allowed actions of the machine that reaches the accept state, and conversely; hence the planning problem has a solution if and only if the machine can be controlled into the accept state. The planning problem has one schema per entry of the program and $O(n)$ ground instances of each, so the reduction is polynomial. Since deciding acceptance for such a machine with a bounded tape is PSPACE-hard, so is deciding whether a planning problem has a solution (PlanSAT), and indeed it is PSPACE-complete.
