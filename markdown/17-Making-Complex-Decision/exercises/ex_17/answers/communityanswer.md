I use the two-state world of the chapter ($Stay$ keeps the state with probability 0.9, $Go$ switches it with probability 0.9), with reward 1 for each step spent in state 1 and 0 in state 0 and a discount $\gamma = 0.9$, which keeps the infinite-horizon utility finite. Then, the new sensor reports 0 with probability 0.9 in state 0 and 0 or 1 with probability 0.5 each in state 1, and the belief state is summarized by $b = b(1)$.

**Qualitative analysis.** The observation 1 is now strong evidence for state 1 (its likelihood ratio is $0.5/0.1 = 5$), while the observation 0 is only weak evidence for state 0 (likelihood ratio $0.9/0.5 = 1.8$). Furthermore, in state 1, where the agent would like to remain, the sensor reports 0 half of the time, which pushes the belief towards state 0 and may make the agent leave a good state. This information is therefore less than with the symmetric 90% sensor and more than with no sensor at all, and the utility function lies between the two corresponding ones. Like any POMDP utility function, it is the upper envelope of the linear functions $\alpha_p \cdot b$ of the conditional plans, and therefore piecewise linear and convex in $b$.

However, the optimal policy does not change: it is still $Go$ when $b < 0.5$ and $Stay$ when $b > 0.5$. Indeed, $Stay$ from belief $b$ and $Go$ from belief $1-b$ lead to the same predicted distribution of the next state, and the immediate reward is $b$; hence, $U(b) - b$ is symmetric around $b = 0.5$. At the next step, $Stay$ brings the predicted probability of state 1 to $0.1 + 0.8b$ and $Go$ to $0.9 - 0.8b$, and the one closer to 1 is preferred, since the expected future reward grows with this probability more than the value of the asymmetric information can change it (a point that I have checked numerically, but not proved).

**Quantitative analysis.** Value iteration in belief space (on a grid of 20001 beliefs, and confirmed by the exact $\alpha$-vector algorithm) gives the following utilities:

| sensor | $U(0)$ | $U(0.25)$ | $U(0.5)$ | $U(0.75)$ | $U(1)$ |
|:-|:-:|:-:|:-:|:-:|:-:|
| perfect (fully observable MDP) | 8.1000 | 8.1700 | 8.2400 | 8.6700 | 9.1000 |
| symmetric, 90% reliable | 7.4520 | 7.5220 | 7.5920 | 8.0220 | 8.4520 |
| 90% in state 0, no information in state 1 | 6.5897 | 6.4474 | 6.4826 | 6.9474 | 7.5897 |
| no information | 5.7857 | 5.3929 | 5.0000 | 5.8929 | 6.7857 |

In all cases $U(1) - U(0) = 1$ (a known state 1 differs from a known state 0 only by the reward of the current step, since $Stay$ from the former and $Go$ from the latter lead to the same distribution), and the policy switches at $b = 0.5$. With the new sensor the agent loses about 1.5 with respect to the fully observable case and gains about 0.8 with respect to the blind one. This is about half of the gain of the symmetric sensor, which is 1.67 over the blind agent at $b = 0$ (and 2.59 at $b = 0.5$, where the new sensor gains 1.48).
