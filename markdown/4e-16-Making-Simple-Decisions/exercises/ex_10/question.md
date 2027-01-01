

In the off-switch problem (Section <a class="sectionRef" title="" href="#">off-switch-section</a>), we have assumed that Harriet acts rationally. Suppose instead that she is <b>Boltzmann-rational</b>, i.e., she follows a randomized policy that chooses action $x$ with a softmax probability:<br>

$$\pi(x) = \frac{e^{\beta U_x}}{\sum_{y} e^{\beta U_y}}\,.$$

1.  Derive the general condition for Robbie to defer to Harriet, assuming that Robbie's prior for Harriet's utility for the immediate action $a$ is $P(u)$.<br>

2.  Determine the minimum value of $\beta$ such that Robbie defers to Harriet in the example of Figure <a class="insideBookFigRef" title="" href="#">off-switch-figure</a>.

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/off-switch-figure.svg" alt="off-switch-figure" style="max-width:70%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/off-switch-figure.svg">off-switch-figure</a></small></figcaption>
</figure>
