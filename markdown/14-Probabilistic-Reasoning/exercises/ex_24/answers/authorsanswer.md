**a.** The classes are $Team$, with instances $A$, $B$, and $C$, and $Match$, with instances $AB$, $BC$, and $CA$. Each team has a quality $Q$ and each match has a $Team_1$ and $Team_2$ and an $Outcome$. The team names for each match are of course fixed in advance. The prior over quality could be uniform and the probability of a win for team 1 should increase with $Q(Team_1)-Q(Team_2)$.

**b.** The random variables are $A.Q$, $B.Q$, $C.Q$, $AB.Outcome$, $BC.Outcome$, and $CA.Outcome$. The network is shown in Figure 1.

**c.** The exact result will depend on the probabilities used in the model. With any prior on quality that is the same across all teams, we expect that the posterior over $BC.Outcome$ will show that $C$ is more likely to win than $B$.

**d.** The inference cost in such a model will be $O(4^{n})$ (each quality variable has 4 values) because all the team qualities become coupled.

**e.** MCMC appears to do well on this problem, provided the probabilities are not too skewed. Our results show scaling behavior that is roughly linear in the number of teams, although we did not investigate very large $n$.

<figure id="soccer-net-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/soccer-net.svg" alt="soccer-net" style="width:336px; max-width:100%">
  <figcaption><center><b>Figure 1: Bayes net showing the dependency structure for the team quality and game outcome variables in the soccer model.</b></center></figcaption>
</figure>
