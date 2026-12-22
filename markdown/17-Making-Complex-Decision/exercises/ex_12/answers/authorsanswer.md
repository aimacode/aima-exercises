1.  Intuitively, the agent wants to get to state 3 as soon as possible, because it will pay a cost for each time step it spends in states 1 and 2. However, the only action that reaches state 3 (action $b$) succeeds with low probability, so the agent should minimize the cost it incurs while trying to reach the terminal state. This suggests that the agent should definitely try action $b$ in state 1; in state 2, it might be better to try action $a$ to get to state 1 (which is the better place to wait for admission to state 3), rather than aiming directly for state 3. The decision in state 2 involves a numerical tradeoff.

2.  The application of policy iteration proceeds in alternating steps of value determination and policy update.

    - *Initialization*: $U \gets \langle -1,\ -2,\ 0\rangle$, $P \gets \langle b,\ b\rangle$.

    - *Value determination*:

      $$\begin{aligned} u_1 &= -1 + 0.1 u_3 + 0.9u_1 \\ u_2 &= -2 + 0.1 u_3 + 0.9u_2 \\ u_3 &= 0 \end{aligned}$$

      That is, $u_1 = -10$ and $u_2 = -20$.

      *Policy update*: In state 1,

      $$\sum_j T(1,a,j)u_j = 0.8 \times (-20) + 0.2 \times (-10) = -18$$

      while

      $$\sum_j T(1,b,j)u_j = 0.1 \times 0 + 0.9 \times (-10) = -9$$

      so action $b$ is still preferred for state 1. In state 2,

      $$\sum_j T(2,a,j)u_j = 0.8 \times (-10) + 0.2 \times (-20) = -12$$

      while

      $$\sum_j T(2,b,j)u_j = 0.1 \times 0 + 0.9 \times (-20) = -18$$

      so action $a$ is preferred for state 2. We set $\mathit{unchanged?} \gets \mathrm{false}$ and proceed.

    - *Value determination*:

      $$\begin{aligned} u_1 &= -1 + 0.1 u_3 + 0.9u_1 \\ u_2 &= -2 + 0.8 u_1 + 0.2u_2 \\ u_3 &= 0 \end{aligned}$$

      Once more $u_1 = -10$; now, $u_2 = -12.5$.

      *Policy update*: In state 1,

      $$\sum_j T(1,a,j)u_j = 0.8 \times (-12.5) + 0.2 \times (-10) = -12$$

      while

      $$\sum_j T(1,b,j)u_j = 0.1 \times 0 + 0.9 \times (-10) = -9$$

      so action $b$ is still preferred for state 1. In state 2,

      $$\sum_j T(2,a,j)u_j = 0.8 \times (-10) + 0.2 \times (-12.5) = -10.5$$

      while

      $$\sum_j T(2,b,j)u_j = 0.1 \times 0 + 0.9 \times (-12.5) = -11.25$$

      so action $a$ is still preferred for state 2. $\mathit{unchanged?}$ remains $\mathrm{true}$, and we terminate.

    Note that the resulting policy matches our intuition: when in state 2, try to move to state 1, and when in state 1, try to move to state 3.

3.  An initial policy with action $a$ in both states leads to an unsolvable problem. The initial value determination problem has the form

    $$\begin{aligned} u_1 &= -1 + 0.2 u_1 + 0.8u_2 \\ u_2 &= -2 + 0.8 u_1 + 0.2u_2 \\ u_3 &= 0 \end{aligned}$$

    and the first two equations are inconsistent. If we were to try to solve them iteratively, we would find the values tending to $-\infty$.

    Discounting leads to well-defined solutions by bounding the penalty (expected discounted cost) an agent can incur at either state. In general, the choice of discount factor can affect the policy that results. In this MDP, however, it does not: for every $\gamma$ in $(0, 1]$ the optimal policy is $b$ in state 1 and $a$ in state 2 (e.g., for $\gamma = 0.5$ the values are $u_1 \approx -1.82$ and $u_2 \approx -3.03$), because from state 2 action $a$ reaches the cheaper state 1 with probability 0.8, while action $b$ leaves the agent in the more expensive state 2 with probability 0.9.
