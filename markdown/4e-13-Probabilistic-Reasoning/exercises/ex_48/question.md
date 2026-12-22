

Assume you are given the Bayes net and the corresponding CPTs shown in Figure 1.<br>

1.  Assume we receive evidence that $A= +a$. If we were to draw samples using rejection sampling, what is the expected fraction of samples that will be <b>rejected</b>?<br>

2.  Next, assume we observed both $A= +a$ and $D= +d$. What are the weights for the following samples under likelihood weighting sampling?<br>

    &emsp;(i) $(+a, -b, +c, +d)$<br>

    &emsp;(ii) $(+a, -b, -c, +d)$<br>

    &emsp;(iii) $(+a, +b, -c, +d)$<br>

3.  Given the samples in the previous question, estimate $P(-b \,|\, +a, +d)$.<br>

4.  Assume we need to (approximately) answer two different inference queries for this graph: $P(C \,|\, +a)$ and $P(C \,|\, +d)$. You are required to answer one query using likelihood weighting and one query using Gibbs sampling. Which query would you answer with which algorithm? Justify your answer.<br>

<figure id="smp2-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/smp2-figure.svg" alt="smp2-figure" style="max-width:100%">
  <figcaption><center><b>Figure 1: A Bayes net for sampling</b></center></figcaption>
</figure>
