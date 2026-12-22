

Consider a naive Bayes classifier with two features, shown below. We have prior information that the probability model can be parameterized by $\lambda$ and $p$, as shown below: Note that $P(X_1 = 0 | Y = 0) = P(X_1 = 1 | Y = 1) = p$ and $P(X_1 | Y) = P(X_2 | Y)$ (they share the parameter $p$). Call this model M1.<br>

<div style="display:inline-block; vertical-align:top; width:40%">
<img src="https://aimacode.github.io/aima-exercises/figures/20-NBLP-1.svg" alt="20-NBLP-1" style="max-width:100%">
</div>

<div style="display:inline-block; vertical-align:top; width:30%">
<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$Y$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(Y)$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$0$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$\lambda$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">1 - $\lambda$</td></tr>
</table>

<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$X_1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$Y$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(X_1 | Y)$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$0$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$0$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$p$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$0$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$1 - p$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$0$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$1 - p$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$p$</td></tr>
</table>
</div>

<div style="display:inline-block; vertical-align:top; width:20%">
<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$X_2$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$Y$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(X_2 | Y)$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$0$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$0$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$p$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$0$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$1 - p$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$0$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$1 - p$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$p$</td></tr>
</table>
</div>

We have a training set that contains all of the following:<br>

<ul>
  <li>
    $n_{000}$ examples with $X_1 = 0$, $X_2 = 0$, $Y = 0$
  </li>
  <li>
    $n_{010}$ examples with $X_1 = 0$, $X_2 = 1$, $Y = 0$
  </li>
  <li>
    $n_{100}$ examples with $X_1 = 1$, $X_2 = 0$, $Y = 0$
  </li>
  <li>
    $n_{110}$ examples with $X_1 = 1$, $X_2 = 1$, $Y = 0$
  </li>
  <li>
    $n_{001}$ examples with $X_1 = 0$, $X_2 = 0$, $Y = 1$
  </li>
  <li>
    $n_{011}$ examples with $X_1 = 0$, $X_2 = 1$, $Y = 1$
  </li>
  <li>
    $n_{101}$ examples with $X_1 = 1$, $X_2 = 0$, $Y = 1$
  </li>
  <li>
    $n_{111}$ examples with $X_1 = 1$, $X_2 = 1$, $Y = 1$
  </li>
</ul>

1.  Solve for the maximum likelihood estimate (MLE) of the parameter $p$ with respect to $n_{000}, n_{100}, n_{010}, n_{110}, n_{001}, n_{101}, n_{011}$, and $n_{111}$.<br>

2.  For each of the following values of $\lambda$, $p$, $X_1$, and $X_2$, classify the value of $Y$<br>

    &emsp;(i) $(\lambda = \frac{3}{4}, p = \frac{5}{8}, X_1 = 0, X_2 = 0)$<br>

    &emsp;(ii) $(\lambda = \frac{3}{5}, p = \frac{3}{7}, X_1 = 0, X_2 = 0)$<br>

3.  Now let's consider a new model M2, which has the same Bayes' Net structure as M1, but where we have a $p_1$ value for $P(X_1 = 0 \mid Y = 0) = P(X_1 = 1 \mid Y = 1) = p_1$ and a separate $p_2$ value for $P(X_2 = 0 \mid Y = 0) = P(X_2 = 1 \mid Y = 1) = p_2$, and we don't constrain $p_1 = p_2$. Let $L_{M1}$ be the likelihood of the training data under model M1 with the maximum likelihood parameters for M1. Let $L_{M2}$ be the likelihood of the training data under model M2 with the maximum likelihood parameters for M2. Are we guaranteed to have $L_{M1} \leq L_{M2}$?
