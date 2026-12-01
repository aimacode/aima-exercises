An agent with utility estimates $U$ and estimated model $P$ acts greedily with respect to them, i.e., it follows the policy

$$\pi_U(s) = \arg\max_a \sum_{s'}P(s'|s,a)U(s')\ ,$$

and what it actually obtains does not depend on $U$ or $P$ any more, but on how $\pi_U$ behaves in the true environment, whose transition model is denoted by $P^\ast$. Value determination (the policy evaluation step of policy iteration) computes this quantity: solving the linear system

$$U^{\pi_U}(s) = R(s) + \gamma\sum_{s'}P^\ast(s'|s,\pi_U(s))U^{\pi_U}(s')\ ,\qquad s\in S\ ,$$

with the true model (directly in $O(n^3)$ time for $n$ states, or approximately by a few simplified Bellman updates) gives the true expected utility of the agent from each state. In contrast, an agent that uses the correct values follows an optimal policy, whose utilities $U^\ast$ are obtained by value or policy iteration on the true MDP. Its expected loss from state $s$ is then $U^\ast(s) - U^{\pi_U}(s) \ge 0$, and the expected loss of the agent is its average over the initial states, $\sum_s P_0(s)\left(U^\ast(s) - U^{\pi_U}(s)\right)$.

Two remarks are in order. The utilities $U$ themselves never enter the computation of the loss, only the policy they induce: an agent whose estimates are far from $U^\ast$ but rank the actions correctly incurs no loss, which is why policy iteration can stop before the utilities have converged. Also, the loss is computed with the true model $P^\ast$, which the agent does not know. The computation is therefore a tool for the designer or for the analysis of learning agents (e.g., to measure the policy loss of an ADP agent in chapter 21), while the agent can only evaluate $\pi_U$ with its own $P$, and the loss it would compute in this way measures the inconsistency of $U$ with respect to $P$, not its true loss.
