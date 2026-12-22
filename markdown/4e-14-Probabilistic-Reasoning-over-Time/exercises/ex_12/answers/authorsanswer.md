**a.** Using d-separation, we can recover the independence relations as shown.

- $S_t \perp\!\!\!\perp S_{t-2} \mid S_{t-1}, A_{1:t-1}$
- $S_t \perp\!\!\!\perp S_{t-2} \mid \Pi, S_{t-1}$
- $S_t \perp\!\!\!\perp S_{t-2} \mid \Pi, S_{t-1}, A_{1:t-1}$

**b.** $P(\Pi, S_t \mid a_{1:t}) \propto \sum_{s_{t-1}} P(\Pi, s_{t-1} \mid a_{1:t-1})P(a_t \mid S_t, \Pi)P(S_t \mid s_{t-1}, a_{t-1})$

**c.** The pseudocode is as follows.

&emsp;1. Elapse time: for each particle $(s_t, \pi_i)$, sample a successor $s_{t+1}$ from $P(S_{t+1} \mid s_t, a_t)$. The policy $\pi'$ in the new particle is $\pi_i$.

&emsp;2. Incorporate evidence: To each new particle $(s_{t+1}, \pi')$, assign weight $P(a_{t+1} \mid s_{t+1}, \pi')$.

&emsp;3. Resample particles from the weighted particle distribution.
