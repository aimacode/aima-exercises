**a.** With $R(s,a)$ the reward is received on leaving $s$ by action $a$, so it moves inside the maximization:

$$U(s) = \max_{a\in A(s)} \Big[ R(s,a) + \gamma \sum_{s'} P(s' \mid s,a)\,U(s') \Big].$$

With $R(s,a,s')$ the reward also depends on the outcome, so it moves inside the expectation:

$$U(s) = \max_{a\in A(s)} \sum_{s'} P(s' \mid s,a)\,\big[ R(s,a,s') + \gamma\, U(s') \big].$$

**b.** Keep the states, actions, transition model and $\gamma$, and define

$$R'(s,a) = \sum_{s'} P(s' \mid s,a)\, R(s,a,s').$$

Then $\sum_{s'} P(s' \mid s,a)[R(s,a,s') + \gamma U(s')] = R'(s,a) + \gamma\sum_{s'}P(s' \mid s,a)U(s')$ for every $U$, so the two MDPs have the same Bellman equations, hence the same utility function and the same Q-values $Q(s,a)$, and therefore the same optimal policies. (More generally, the expected discounted reward of every policy is the same in the two MDPs, since by linearity of expectation only the expected reward of each step matters.)

**c.** An $R(s,a)$ cannot be expressed as a function of $s$ alone on the same states, so I add states. For each pair $(s,a)$ add a new state $s_a$ ("in $s$, having committed to $a$"). In the new MDP:
- in an original state $s$, $R'(s)=0$, and action $a$ leads deterministically to $s_a$;
- in $s_a$, $R'(s_a) = R(s,a)$, there is a single action, and it leads to $s'$ with probability $P(s' \mid s,a)$;
- the discount factor is $\gamma' = \sqrt{\gamma}$, since each original step now takes two steps.

With the $R(s)$ convention $U(s) = R(s) + \gamma\max_a\sum_{s'}P(s' \mid s,a)U(s')$, the new Bellman equations are

$$U'(s) = \gamma'\max_a U'(s_a), \qquad U'(s_a) = R(s,a) + \gamma'\sum_{s'} P(s' \mid s,a)\, U'(s').$$

Substituting the second into the first and setting $V(s) = U'(s)/\gamma'$,

$$V(s) = \max_a \Big[R(s,a) + \gamma \sum_{s'} P(s' \mid s,a)\, V(s')\Big],$$

which is the Bellman equation of the original MDP. So $V=U$, i.e., $U'(s) = \sqrt{\gamma}\,U(s)$, and the action chosen in $s$ (the one leading to the best $s_a$) is an optimal action of the original MDP; conversely, every optimal policy of the original MDP gives an optimal policy of the new one. For $\gamma=1$ no change of discount is needed.
