The world is undiscounted ($\gamma=1$), the terminal states have rewards $+1$ and $-1$, and every other state has reward $R$.

**Linearity.** For a fixed policy $\pi$ that reaches a terminal state with probability 1 (a proper policy), the utilities satisfy $\mathbf{U}^\pi = R\,\mathbf{1} + \mathbf{r} + \mathbf{P}_\pi \mathbf{U}^\pi$ on the nonterminal states, where $\mathbf{P}_\pi$ is the transition matrix among nonterminal states and $\mathbf{r}$ the expected terminal reward collected in one step. Hence

$$\mathbf{U}^\pi = (\mathbf{I}-\mathbf{P}_\pi)^{-1}(\mathbf{r} + R\,\mathbf{1}),$$

which is linear in $R$; the slope of $U^\pi(s)$ is minus the expected number of steps before termination from $s$. The optimal utility $U^*(s) = \max_\pi U^\pi(s)$ is the maximum of finitely many linear functions, hence piecewise linear and convex in $R$, and the optimal policy changes exactly at the breakpoints, where two policies have equal value. They can be found by computing the optimal policy (policy iteration with exact evaluation) on a fine grid of values of $R$ and then locating each change by bisection, or exactly by intersecting the lines of the two adjacent policies.

**Thresholds.** For $R\ge 0$ the problem is degenerate: with $R>0$ the best thing is never to terminate (infinite utility), so the agent avoids both exits, and $R=0$ is a threshold. For $R<0$ my computation gives the following regimes, writing the policy in the states (1,1), (2,1), (3,1), (4,1), (1,2), (3,2), (1,3), (2,3), (3,3) (the last four never change: $Up$ in (1,2), $Right$ in (1,3), (2,3), (3,3)):

| range of $R$ | (1,1) | (2,1) | (3,1) | (4,1) | (3,2) |
|:-:|:-:|:-:|:-:|:-:|:-:|
| $R < -1.6497$ | Right | Right | Right | Up | Right |
| $-1.6497 < R < -1.5643$ | Right | Right | Right | Up | Up |
| $-1.5643 < R < -0.7311$ | Right | Right | Up | Up | Up |
| $-0.7311 < R < -0.4526$ | Up | Right | Up | Up | Up |
| $-0.4526 < R < -0.0850$ | Up | Right | Up | Left | Up |
| $-0.0850 < R < -0.0448$ | Up | Left | Up | Left | Up |
| $-0.0448 < R < -0.0274$ | Up | Left | Left | Left | Up |
| $-0.0274 < R < -0.0221$ | Up | Left | Left | Left | Left |
| $-0.0221 < R < 0$ | Up | Left | Left | Down | Left |
| $R > 0$ | any policy that avoids the terminal states | | | | |

So the thresholds are approximately $-1.6497$, $-1.5643$, $-0.7311$, $-0.4526$, $-0.0850$, $-0.0448$, $-0.0274$, $-0.0221$ and $0$. When life is very painful the agent heads for the nearest exit, even the $-1$ one; as $R$ increases it takes progressively longer and safer routes, first avoiding the $-1$ exit from (3,2), then going round the top from the bottom row, and finally, near 0, taking moves (such as $Left$ in (3,2) and $Down$ in (4,1)) that can only bump into walls rather than risk falling into the $-1$ state. The thresholds $-1.6497$, $-0.7311$, $-0.4526$, $-0.0850$ and $-0.0274$ agree, up to rounding, with those quoted in the discussion of Figure 17.2 in the book; the others are changes in a single state that the figure does not show separately. For instance, the policy of Figure 17.2(a) is optimal only for $-0.0448 < R < -0.0274$: for $R$ slightly below $-0.0448$, $Up$ in (3,1) is better than $Left$ (at $R=-0.06$ their expected utilities are 0.568 and 0.509). I computed the values by solving the linear systems exactly, and checked them against `value_iteration` in aima-python with $\gamma$ very close to 1.
