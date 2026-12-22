The policy evaluation algorithm calculates $U^{\pi}(s)$ for a given policy $\pi$. The policy for an agent that thinks $U$ is the true utility and $P$ is the true model would be based on Equation (17.4):

$$\pi(s) = \mathop{\rm argmax}_{a\in A(s)} \sum\limits_{s'} P(s'\mid s,a) [R(s,a,s') + \gamma U(s')]\ .$$

Given this policy, the policy loss compared to the true optimal policy, starting in state $s$, is just $U^{\pi^*}(s) - U^{\pi}(s)$.
