

Consider the following deterministic MDP with 1-dimensional continuous states and actions and a finite task horizon:<br>

<b>State Space</b> $\mathcal{S}$: $\mathbb{R}$<br>

<b>Action Space</b> $\mathcal{A}$: $\mathbb{R}$<br>

<b>Reward Function</b>: $R(s, a, s') = -qs^2 - ra^2$ where $r \gt 0$ and $q \geq 0$<br>

<b>Deterministic Dynamics/Transition Function:</b> $s' = cs + da$ (i.e., the next state $s'$ is a deterministic function of the action $a$ and current state $s$)<br>

<b>Task Horizon:</b> $T \in \mathbb{N}$<br>

<b>Discount Factor:</b> $\gamma = 1$ (no discount factor)<br>

Hence, we would like to maximize a quadratic reward function that rewards small actions and staying close to the origin. In this problem, we will design an optimal agent $\pi_t^*$ and also solve for the optimal agent's value function $V_t^*$ for all timesteps.<br>

By induction, we will show that $V_t^*$ is quadratic. Observe that the base case $t=0$ trivially holds because $V_0^*(s) = 0$. For all parts below, assume that $V_t^*(s) = -p_t s^2$ (Inductive Hypothesis).<br>

1.  &emsp;(i) Write the equation for $V_{t+1}^*(s)$ as a function of $s$, $q$, $r$, $a$, $c$, $d$, and $p_{t}$. If your expression contains $max$, you do not need to simplify the $max$.<br>

    &emsp;(ii) Now, solve for $\pi_{t+1}^*(s)$. Recall that you can find local maxima of functions by computing the first derivative and setting it to 0.<br>

2.  Assume $\pi_{t+1}^* = k_{t+1}s$ for some $k_{t+1}\in\mathbb{R}$. Solve for $p_{t+1}$ in $V_{t+1}^*(s) = -p_{t+1}s^2$.
