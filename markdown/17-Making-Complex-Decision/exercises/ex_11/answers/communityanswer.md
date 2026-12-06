After the first move the agent is on a fixed path: $Up$ leads to the square with reward $+50$ and then through 100 squares of reward $-1$ (the last of which is terminal), while $Down$ leads to the square with reward $-50$ and then through 100 squares of reward $+1$. With the start state of reward 0 at time 0, the discounted utilities of the two actions are

$$U(Up) = 50\gamma - \sum_{k=2}^{101} \gamma^k = 50\gamma - \frac{\gamma^2 (1-\gamma^{100})}{1-\gamma} , \qquad U(Down) = -50\gamma + \frac{\gamma^2 (1-\gamma^{100})}{1-\gamma} = -U(Up) ,$$

and therefore $Up$ is preferred if and only if $U(Up) > 0$, i.e., when

$$\sum_{k=1}^{100} \gamma^k = \frac{\gamma (1-\gamma^{100})}{1-\gamma} < 50 .$$

Its left-hand side increases with $\gamma$ from 0 to 100, so that there is a single threshold $\gamma^* \approx 0.98440$ (found by bisection): the agent should choose $Up$ for $\gamma < \gamma^*$, $Down$ for $\gamma > \gamma^*$, and is indifferent at $\gamma = \gamma^*$, where both utilities are 0. For instance, one has $U(Up) = 45 - 8.1\,(1 - 0.9^{100}) \approx 36.900$ for $\gamma = 0.9$, $U(Up) \approx 7.348$ for $\gamma = 0.98$ and $U(Up) \approx -12.635$ for $\gamma = 0.99$ (with $U(Down) = -U(Up)$ in each case); value iteration on the $101 \times 3$ world gives the same numbers.

This threshold is rather close to 1, since the $+50$ is received at once while the $-1$ (or the $+1$) is spread over 100 steps. Thus, an agent that discounts the future even slightly takes the immediate gain, as in the example of the lake, and only an agent that weighs the 100th step almost as much as the first one sees that the cumulated losses exceed it.
