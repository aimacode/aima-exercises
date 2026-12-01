Direct utility estimation treats the reward-to-go observed from each visit to a state as a sample of the utility of that state, and needs the end of the trial only to compute it, since with terminal states the reward-to-go is a finite sum. With discounting and no terminal states, the sample for a visit to state $s$ at time $t$ is the discounted sum $\sum_{k\ge 0}\gamma^kR(s_{t+k})$, which is an infinite sum over a single, never-ending trial; the method can be modified in either of two ways.

**Truncation.** The tail of the sum beyond a horizon $H$ is at most $\gamma^HR_{\max}/(1-\gamma)$ in absolute value; choosing $H$ so that this bound is below a tolerance $\epsilon$, i.e., $H \ge \log\left(\epsilon(1-\gamma)/R_{\max}\right)/\log\gamma$, the truncated sum

$$u_t = \sum_{k=0}^{H-1}\gamma^kR(s_{t+k})$$

is a sample of $U^\pi(s_t)$ with a bias of at most $\epsilon$, and it becomes available at time $t+H$. In practice, the agent keeps the last $H$ rewards in a buffer, computes $u_t$ at time $t+H$, and updates the running average of the utility of $s_t$ with it, as with the rewards-to-go of a trial. Equivalently, the single run is cut into overlapping "trials" of length $H$, one starting at each time step.

**Restarts.** If the environment allows it, the agent can also be restarted in states of its choice (or the run can be cut into independent segments, by waiting for the effect of the past to vanish), each segment being treated as a trial truncated at $H$.

Either way the samples from nearby visits are strongly correlated, since they share most of their rewards, and therefore the estimates converge more slowly than the number of samples suggests. As with terminal states, the method still ignores the Bellman equations that link the utilities of neighboring states, which is why ADP or TD learning (which need neither terminal states nor truncation, since they bootstrap from the current estimate of $U(s_{t+1})$) are usually preferable in this setting.
