

Consider the problem of inferring which policy an observed agent is following, as in apprenticeship learning. We are observing an agent's actions in an MDP and are trying to determine which out of a set $\{ \pi_1, \ldots, \pi_n \}$ the agent is following. Let the random variable $\Pi$ take values in that set and represent the policy that the agent is acting under. We consider only <i>stochastic</i> policies, so that $A_t$ is a random variable with a distribution conditioned on $S_t$ and $\Pi$. As in a typical MDP, $S_t$ is a random variable with a distribution conditioned on $S_{t-1}$ and $A_{t-1}$. The agent acting in the environment knows what state it is currently in (as is typical in the MDP setting). Unfortunately, however, we, the observer, cannot see the states $S_t$. Thus we are forced to use an adapted particle filtering algorithm to solve this problem. Concretely, we will develop an efficient algorithm to estimate $P(\Pi \mid a_{1:t})$.<br>

The Bayes net for this problem is in Figure 1.<br>

1.  For $t \gt 10$, what sets of variables need to be given for $S_t \perp\!\!\!\perp S_{t-2}$?<br>

2.  We will compute our estimate for $P(\Pi \mid a_{1:t})$ by coming up with a recursive algorithm for computing<br>

    $P(\Pi, S_t \mid a_{1:t})$. (We can then sum out $S_t$ to get the desired distribution; in this problem we ignore that step.) Write a recursive expression for $P(\Pi, S_t \mid a_{1:t})$ in terms of the CPTs of the Bayes net. Hint: Think about the forward algorithm.<br>

3.  We now try to adapt particle filtering to approximate this value. Each particle will contain a single state $s_t$ and a potential policy $\pi_i$. Write pseudocode for the body of the loop in our adapted particle filtering algorithm. Specifically, write the prediction step, which samples the next state of each particle, and the step that weights the particles by the evidence. Remember, we want to approximate $P(\Pi, S_t \mid a_{1:t})$.<br>

<figure id="pfdp-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/pfdp-figure.svg" alt="pfdp-figure" style="max-width:100%">
  <figcaption><center><b>Figure 1: Bayes net for Exercise <a class="exerciseRef" title="" href="#">14.PFDP</a>.</b></center></figcaption>
</figure>
