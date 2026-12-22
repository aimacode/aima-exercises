

Transportation researchers are trying to improve traffic in the city but, in order to do that, they first need to estimate the location of each of the cars in the city. They need our help to model this problem as an inference problem of an HMM. For this question, assume that only <i>one</i> car is being modeled.<br>

1.  We define the variables as follows: $X$, the location of the car; $S$, the noisy location of the car from the signal strength at a nearby cell phone tower; and $G$, the noisy location of the car from GPS. In our HMM model Figure 1, the signal-dependent location $S_t$ not only depends on the current state $X_t$ but also depends on the previous state $X_{t-1}$.<br>

    We want to compute the belief $P(x_t|s_{1:t}, g_{1:t})$. In this part we consider an update that combines the dynamics and observation update in a <i>single</i> update. Complete the <b>forward update</b> expression by filling in the expression of the form:<br>

    $$P(x_t|s_{1:t}, g_{1:t}) = \underline{\mbox{}} \quad P(x_{t-1}|s_{1:t-1}, g_{1:t-1}).$$

2.  We consider extending the Viterbi algorithm for the HMM from the previous part. We want to find the most likely sequence of states $X_{1:T}$ given the sequence of observations $s_{1:T}$ and $g_{1:T}$. Find the dynamic programming update for $t\gt 1$ for the modified HMM of the following form:<br>

    $$m_t[x_t] = \underline{\mbox{}} \quad m_{t-1}[x_{t-1}].$$

<figure id="trfc-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/trfc-figure.svg" alt="trfc-figure" style="max-width:100%">
  <figcaption><center><b>Figure 1: HMM for Exercise <a class="exerciseRef" title="" href="#">14.TRFC</a>.</b></center></figcaption>
</figure>
