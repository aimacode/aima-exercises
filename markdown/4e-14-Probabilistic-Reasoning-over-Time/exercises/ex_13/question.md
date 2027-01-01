

Consider the DBN in Figure <a class="insideBookFigRef" title="" href="#">dbn-examples-figure</a>(b). In the chapter, the battery level $\mathit{Battery}_t$ and the battery meter reading $\mathit{BMeter}_t$ are assumed to be integer-valued with a range of 0 to 5. In this exercise, we will look at a more realistic model where they are continuous variables; for simplicity we will assume a range $[0,1]$.<br>

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/dbn-examples-figure.svg" alt="dbn-examples-figure" style="max-width:70%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/dbn-examples-figure.svg">dbn-examples-figure</a></small></figcaption>
</figure>

1.  Give exact expressions for the sensor model $P(\mathit{BMeter}_t \,|\, \mathit{Battery}_t)$, for both beta distributions and truncated normal distributions, where the mode is at the true value and the standard deviation is 0.1. (Details of these distributions are available in many online sources.) Plot the conditional distributions for $\mathit{Battery}_t= 0.0,\ 0.2,\ 0.4,\ 0.6,\ 0.8,\ 1.0$.<br>

2.  Describe in detail a suitable distribution for the transition model $P(\mathit{Battery}_{t+1} \,|\, \mathit{Battery}_t, {\dot{\mathbf{X}}}_t)$, where ${\dot{\mathbf{X}}}_t$ is a two-dimensional velocity vector. You may assume that the battery drains at a small constant rate $r$ plus an amount proportional to the absolute velocity of the robot, with a standard deviation that is also proportional to the absolute velocity. Remember that the battery charge cannot go below zero and cannot increase.<br>

3.  Explain how to integrate a $\mathit{Charging}_t$ variable into the DBN, which is true just when the robot is plugged into the charging station.<br>

4.  What might a reasonable prior $P(\mathit{Battery}_0)$ look like?
