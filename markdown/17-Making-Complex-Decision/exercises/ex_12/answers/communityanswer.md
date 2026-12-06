**a.** State 3 is the only exit and has reward 0, while every step spent in states 1 and 2 costs 1 or 2, so the agent wants to reach state 3 and to wait in the cheaper state 1 while doing so. Only action $b$ can reach state 3, so the optimal action in state 1 is $b$ (action $a$ would only move the agent to the more expensive state 2). In state 2 there is a trade-off: $b$ exits directly but waits in the expensive state, while $a$ moves to state 1 first and then waits there; since action $a$ succeeds with probability 0.8 and the waiting time with $b$ is long (10 steps on average), $a$ should be better in state 2, which the computation confirms.

**b.** With $\gamma=1$ and $U(3)=0$, the utilities satisfy $U(s) = R(s) + \sum_{s'}P(s' \mid s,\pi(s))U(s')$.

*Iteration 1*, $\pi = (b, b)$. Evaluation:
$U_1 = -1 + 0.9\,U_1 \Rightarrow U_1 = -10$; $U_2 = -2 + 0.9\,U_2 \Rightarrow U_2 = -20$.
Improvement (expected utility of the next state):
- state 1: $a$: $0.8U_2 + 0.2U_1 = -16 - 2 = -18$; $b$: $0.1\cdot0 + 0.9U_1 = -9$. Keep $b$.
- state 2: $a$: $0.8U_1 + 0.2U_2 = -8 - 4 = -12$; $b$: $0.9U_2 = -18$. Change to $a$.

*Iteration 2*, $\pi = (b, a)$. Evaluation:
$U_1 = -1 + 0.9U_1 \Rightarrow U_1 = -10$; $U_2 = -2 + 0.8U_1 + 0.2U_2 \Rightarrow 0.8U_2 = -10 \Rightarrow U_2 = -12.5$.
Improvement:
- state 1: $a$: $0.8(-12.5)+0.2(-10) = -12$; $b$: $0.9(-10) = -9$. Keep $b$.
- state 2: $a$: $0.8(-10)+0.2(-12.5) = -10.5$; $b$: $0.9(-12.5) = -11.25$. Keep $a$.

The policy is unchanged, so policy iteration stops: the optimal policy is $\pi(1)=b$, $\pi(2)=a$, with $U(1)=-10$ and $U(2)=-12.5$.

**c.** With $\pi=(a,a)$ the agent moves back and forth between states 1 and 2 and never reaches the terminal state, so in the undiscounted problem both utilities are $-\infty$. The evaluation equations

$$U_1 = -1 + 0.2U_1 + 0.8U_2, \qquad U_2 = -2 + 0.8U_1 + 0.2U_2$$

have no solution: adding them gives $0 = -3$. So the policy-evaluation step fails (the linear system is singular), and policy iteration cannot proceed; with iterative evaluation the values just keep decreasing.

Discounting fixes this: with $\gamma<1$ every policy has finite utilities, the system $(\mathbf{I}-\gamma\mathbf{P}_\pi)\mathbf{U}=\mathbf{R}$ is always nonsingular, and policy iteration from $(a,a)$ converges (for $\gamma=0.9$, for instance, $(a,a)$ gives $U=(-14.68,-15.32)$, the first improvement step yields $(b,b)$ and the second one $(b,a)$).

Here the optimal policy does not depend on $\gamma$. Under $(b,a)$,

$$U_1 = \frac{-1}{1-0.9\gamma}, \qquad U_2 = \frac{-2+0.8\gamma U_1}{1-0.2\gamma} = \frac{-(2-\gamma)}{(1-0.9\gamma)(1-0.2\gamma)},$$

and the policy is greedy with respect to its own utilities if $0.9U_1 \ge 0.8U_2+0.2U_1$ (state 1) and $0.8U_1+0.2U_2 \ge 0.9U_2$ (state 2), i.e., $U_2 \le \frac{7}{8}U_1$ and $U_2 \le \frac{8}{7}U_1$. Since $U_1<0$, the second condition is the stronger one, and it reduces to $\frac{2-\gamma}{1-0.2\gamma} \ge \frac{8}{7}$, i.e., $14-7\gamma \ge 8-1.6\gamma$, i.e., $\gamma \le 1.11$. So $(b,a)$ is optimal for every $\gamma \in (0,1]$. In general, of course, the optimal policy can depend on $\gamma$, since $\gamma$ sets how much future costs weigh against immediate ones.
