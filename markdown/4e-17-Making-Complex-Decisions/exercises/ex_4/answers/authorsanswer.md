1.  $3 N$. At $V_0$ the value of the goal is correct. At $V_1$ all cells next to the goal are non-zero, at $V_2$ all cells next to those are nonzero, and so on.

2.  $(\gamma p)^{3 N}/\gamma$. The value update of a cell $c$ in this problem is $V'(c) = p(r_{c'} + \gamma V(c')) + (1-p)\gamma V(c)$. The first time the value of a state becomes non-zero, the value is $V'(c) = p(r_{c'} + \gamma V(c'))$.

    $$\begin{aligned} V'(g)&= p(1 + \gamma V(goal)) = p &\text{for a cell $g$ adjacent to the goal.}\\ V'(c) &= p\gamma V(c') &\text{for other cells since the reward is $0$.} \end{aligned}$$

    Carrying out the value recursion, the goal reward $+1$ is multiplied by $p$ for the step to the goal and $p\gamma$ for each further step. The number of steps from the start to the goal is $3N$, the Manhattan distance in the cube. The first non-zero $V(0,0,0)$ is $(\gamma p)^{3N} / \gamma$ since every step multiplies in $p\gamma$ except the last step to the goal, which multiplies in $p$. Equivalently, the first non-zero value is $p(\gamma p)^{3N - 1}$ with $(\gamma p)^{3N -1}$ for all the steps from the start to a cell adjacent to the goal and $p$ for the transition to the goal.

3.  $\frac{1}{\gamma} \left(\frac{\gamma p}{1 - \gamma + \gamma p}\right)^{3 N}$

    To see why, let $V^*(d)$ be the value function of states whose Manhattan distance from the goal is $d$. By symmetry, all states with the same Manhattan distance from the goal will have the same value. Write the Bellman equations:

    $$\begin{aligned} V^*(d) &= \gamma (1-p) V^*(d) + \gamma p V^*(d-1) \qquad \text{ for all } d \gt 1\\ V^*(1) &= p + \gamma (1-p) V^*(1) + \gamma p V^*(0) \\ V^*(0) &= \gamma V^*(0) \end{aligned}$$

    and solve starting with $V^*(0) = 0$ to get the answer.
