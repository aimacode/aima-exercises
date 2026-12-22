

Consider a Bayes net over the random variables $A, B, C, D, E$ with the structure shown in Figure 1, with full joint distribution $P(A,B,C,D,E)$.<br>

1.  Consider the marginal distribution $P(A, B, D, E) = \sum_c P(A, B, c, D, E)$, where $C$ was eliminated. Draw the minimal Bayes net that is guaranteed to be able to represent this distribution.<br>

2.  Assume we are given an observation: $A= a$. Draw the minimal Bayes net that is guaranteed to be able to represent the distribution $P'(B,C,D,E) = P(B,C,D,E \,|\, A= a)$.<br>

3.  Assume we are given two observations: $D= d, E= e$. Draw the minimal Bayes net that is guaranteed to be able to represent the distribution $P''(A,B,C) = P(A,B,C \,|\, D= d, E=e)$.<br>

<figure id="abde-figure">
  <div style="text-align:center"> <img src="https://aimacode.github.io/aima-exercises/figures/fa12_midterm2_bayes_marg.svg" alt="fa12_midterm2_bayes_marg" style="height:144px; max-width:100%">
  </div>
  <figcaption><center><b>Figure 1: A Bayes net over the random variables $A, B, C, D, E$.</b></center></figcaption>
</figure>
