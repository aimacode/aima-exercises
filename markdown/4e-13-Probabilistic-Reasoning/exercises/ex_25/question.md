

Suppose that a patient can have a symptom ($S$) that can be caused by two different diseases ($A$ and $B$). Disease $A$ is much rarer, but there is a test $T$ that tests for the presence of $A$. The Bayes net and corresponding conditional probability tables for this situation are shown in Figure 1.<br>

1.  Compute the entry $\mathbf{P} (-a, -t, +b, +s)$ from the joint distribution.<br>

2.  What is the probability that a patient has disease $A$ given that they have disease $B$?<br>

3.  What is the probability that a patient has disease $A$ given that they have symptom $S$, disease $B$, and test $T$ returns positive?<br>

4.  What is the probability that a patient has disease $A$ given that they have symptom $S$ and test $T$ returns positive?<br>

5.  Suppose that both diseases $A$ and $B$ become more likely as a person ages. Add any necessary variables and/or arcs to the Bayes net to represent this change. For any variables you add, <i>briefly</i> (one sentence or less) state what they represent. Also, state one independence or conditional independence assertion that is <i>removed</i> due to your changes.<br>

6.  Based only on the structure of the (new) Bayes net given in Figure 2, decide whether the following conditional independence assertions are guaranteed to be true, guaranteed to be false, or cannot be determined by the structure alone.<br>

    &emsp;(i) $V \perp\!\!\!\perp W$<br>

    &emsp;(ii) $V \perp\!\!\!\perp W \mid U$<br>

    &emsp;(iii) $V \perp\!\!\!\perp W \mid U,Y$<br>

    &emsp;(iv) $V \perp\!\!\!\perp Z \mid U, X$<br>

    &emsp;(v) $X \perp\!\!\!\perp Z \mid W$<br>

<figure id="btst-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/btst-figure.svg" alt="btst-figure" style="max-width:100%">
  <figcaption><center><b>Figure 1: A Bayes net with a test for disease.</b></center></figcaption>
</figure>

<figure id="btst2-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/fa10_midterm_bayesnet_3.svg" alt="fa10_midterm_bayesnet_3" style="width:30%">
  <figcaption><center><b>Figure 2: A simple Bayes net.</b></center></figcaption>
</figure>
