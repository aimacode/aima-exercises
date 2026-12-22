

Assume the elevator of the Disney Tower of Terror $E$ follows a Markovian process and has $m$ floors at which it can stop. In the dead of night, you install a sensor $S$ at the top of the shaft that gives approximate distance measurements, quantized into $n$ different distance bins. Assume that the elevator stops at $T$ floors as part of the ride and the initial distribution of the elevator is uniform over the $m$ floors as shown in Figure 1.<br>

You want to know the most probable sequence of (hidden) states $X_{1:T}$ given your observations $y_{1:T}$ from the sensor, so you turn to the Viterbi algorithm, which performs the following update at each step:<br>

$$\begin{aligned} \mathbf{m}_t[x_t] &= P(y_t \,|\, x_t) \max_{x_{t-1}} \left[ P(x_t \,|\, x_{t-1})\, \mathbf{m}_{t-1}[x_{t-1}]\right] \\ a_t[x_t] &= \arg\max_{x_{t-1}} P(x_t \,|\, x_{t-1})\, \mathbf{m}_{t-1}[x_{t-1}] \end{aligned}$$

1.  What is the runtime and space complexity of the Viterbi algorithm to determine all previous states for this scenario?<br>

2.  If we only want to determine the previous $K$ states, what is the runtime and space complexity of the Viterbi algorithm to determine the previous $K$ states?<br>

3.  Suppose you instead only wish to determine the current distribution (at time $T$) for the elevator, given your $T$ observations, so you use the forward algorithm, with update step shown here:<br>

    $$\begin{aligned} P(X_t \,|\, y_{1:t}) &\propto P(y_t \,|\, X_t) \sum_{x_{t-1}} P(X_t \,|\, x_{t-1})\, P(x_{t-1} \,|\, y_{1:t-1}) \end{aligned}$$

    Additionally, from your previous analysis, you note that there are some states which are unreachable from others (e.g., the elevator cannot travel from the top floor to the bottom in a single timestep). Specifically, from each state, there are between $G/2$ and $G$ states which can be reached in the next timestep, where $G \lt m$. What is the runtime and space complexity for the forward algorithm to estimate the current state at time $T$, assuming we ignore states that cannot be reached in each update?<br>

4.  Suppose you decide to use a particle filter instead of the forward algorithm. What is the runtime of a particle filter with $P$ particles?<br>

<figure id="elev-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/elev-figure.svg" alt="elev-figure" style="max-width:100%">
  <figcaption><center><b>Figure 1: Disney Tower for Exercise <a class="exerciseRef" title="" href="#">14.ELEV</a>.</b></center></figcaption>
</figure>
