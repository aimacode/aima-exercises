**a.** For $P(A, B, D, E)$ we have

<div style="text-align:center">
<img src="https://aimacode.github.io/aima-exercises/figures/fa12_midterm2_bayes_marg_q1_ans.svg" alt="fa12_midterm2_bayes_marg_q1_ans" style="height:144px; max-width:100%">
</div>

The high level overview for these types of problems is that the resultant graph must be able to encode the same conditional independence assumptions from the initial Bayes net. In the BN above, we have the following independence assumptions:

- $A \perp\!\!\!\perp B$
- $A \perp\!\!\!\perp D \,|\, C$
- $B \perp\!\!\!\perp D \,|\, C$
- $A \perp\!\!\!\perp E \,|\, C$
- $B \perp\!\!\!\perp E \,|\, C$
- $D \perp\!\!\!\perp E \,|\, C$

When we marginalize out C, we remove C from the graph. The conditional independence assumptions involving C no longer matter, so we just need to preserve:

$$A \perp\!\!\!\perp B\ .$$

The graph shown guarantees this. The arrow between $D$ and $E$ could go either way.

**b.** For $P'(B,C,D,E) = P(B,C,D,E \,|\, A= a)$, we have

<div style="text-align:center">
<img src="https://aimacode.github.io/aima-exercises/figures/fa12_midterm2_bayes_marg_q2_ans.svg" alt="fa12_midterm2_bayes_marg_q2_ans" style="height:144px; max-width:100%">
</div>

Observing $A$ fixes its value and removes it from the Bayes net. By d-separation no further dependence is introduced.

**c.** For $P''(A,B,C) = P(A,B,C \,|\, D= d, E=e)$ we have

<div style="text-align:center">
<img src="https://aimacode.github.io/aima-exercises/figures/fa12_midterm2_bayes_marg_q3_ans.svg" alt="fa12_midterm2_bayes_marg_q3_ans" style="height:144px; max-width:100%">
</div>

Observing $D$ and $E$ makes an active path to their parent $C$, which in turn activates the common-effect triple ABC and renders $A$ and $B$ dependent.
