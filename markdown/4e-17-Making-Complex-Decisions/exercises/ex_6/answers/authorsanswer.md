1.  (i) True. One iteration of value iteration is $O(|S|^2|A|)$, whereas one iteration of policy iteration is $O(|S|^3)$, so value iteration is generally faster when $|A|\ll |S|$.

    (ii) False. Consider an infinite horizon setting where we have $2$ states $A, B$, where we can alternate between $A$ and $B$ forever, gaining a reward of $1$ each transition, or exit from $B$ with a reward of $100$. In the case that $\gamma = 1$, the optimal policy is to forever oscillate between $A$ and $B$. If $\gamma = \frac{1}{2}$, then it is optimal to exit.

2.  (i) $V^*(A)=25$, $V^*(B)=\frac{25}{8}$.

    (ii) 6.

    (iii) (I), (II), (III).

    - $R_1$: Scaling the reward function does not affect the optimal policy, as it scales all Q-values by $10$, which retains ordering.
    - $R_2$: Since reward is discounted, the agent would get more reward exiting than infinitely cycling between states.
    - $R_3$: The only positive reward remains to be from exiting state $+100$ and $+1$, so the optimal policy doesn't change.
    - $R_4$: With negative reward at every step, the agent would want to exit as soon as possible, which means the agent would not always exit at the bottom-right square.

3.  (i) $50 \lt x \lt \infty$. We go left if $Q(C,\leftarrow) \gt Q(C,\rightarrow)$. $Q(C,\leftarrow) = \frac{1}{8}x$, and $Q(C,\rightarrow) = \frac{100}{16}$. Solving for $x$, we get $x \gt 50$.

    (ii) $50\leq x \leq 200$. The two states that will take the longest for value iteration to become non-zero from either $+x$ or $+100$, are states $C$, and $D$, where $D$ is defined as the state to the right of $C$. $C$ will become nonzero at iteration $4$ from $+x$, and $D$ will become nonzero at iteration $4$ from $+100$. We must bound $x$ so that the optimal policy at $D$ does not choose to go to $+x$, or else value iteration will take $5$ iterations. Similar reasoning for $C$ and $+100$. Then our inequalities are $\frac{1}{8}x \geq \frac{100}{16}$ and $\frac{1}{16}x \leq \frac{100}{8}$. Simplifying, we get the following bound on $x$: $50 \leq x \leq 200$.

    (iii) $4$. See the explanation for the part above.
