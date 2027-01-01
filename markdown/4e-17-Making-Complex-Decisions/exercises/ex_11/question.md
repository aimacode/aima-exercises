

Silver and Veness (2011) describe the POMCP algorithm for approximate online decision-making in POMDPs. It is essentially a combination of the UCT algorithm and a particle filter to represent and update belief states.<br>

1.  Implement the POMCP algorithm as described. The algorithm itself should make no assumptions about how the POMDP model is implemented; that is, view it as an abstract data type.<br>

2.  For this part, use simple, atomic representations for states and percepts, with matrices for transition and sensor models. (See, for example, Section <a class="sectionRef" title="" href="#">hmm-section</a>.) Create a model for the $4\times 3$ POMDP and apply the algorithm to solve it. Measure the POMCP agent's performance as a function of the number of particles and the number of rollouts.<br>

3.  Now consider models represented as dynamic decision networks. Apply POMCP to solve vacuum worlds with stochastic dirt (see, for example, Figure <a class="insideBookFigRef" title="" href="#">vacuum-dbn-figure</a>), with a reward function based on the number of clean squares at the current step.

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/vacuum-dbn-figure.svg" alt="vacuum-dbn-figure" style="max-width:70%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/vacuum-dbn-figure.svg">vacuum-dbn-figure</a></small></figcaption>
</figure>
