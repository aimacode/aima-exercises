

A non-angler, curious to know what counts as a good day of fishing ($F$) at the lake and puzzled by the phenomenon that it can sometimes be a good day even when no fish are caught, decides to create a naive Bayes model with $F$ as the Boolean class variable and three features: whether it rained ($R$), how many fish were caught ($C$) with values $\{\mathit{none},\mathit{some},\mathit{lots}\}$, and whether it was windy ($W$). A naive Bayes net is shown in Figure 1.<br>

1.  Here are some plausible probability tables estimated from (entirely made up) data:<br>

    <table style="border-collapse:collapse; margin:0.5em auto">
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$P(F= \mathit{false})$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(F= \mathit{true})$</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.9</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.1</td></tr>
    </table>

    <table style="border-collapse:collapse; margin:0.5em auto">
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$F$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(W= \mathit{false}\,|\, F)$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(W= \mathit{true}\,|\, F)$</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$\mathit{false}$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.5</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.5</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$\mathit{true}$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.8</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.2</td></tr>
    </table>

    <table style="border-collapse:collapse; margin:0.5em auto">
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$F$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(C= \mathit{none}\,|\, F)$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(C= \mathit{some}\,|\, F)$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(C= \mathit{lots}\,|\, F)$</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$\mathit{false}$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.7</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.2</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.1</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$\mathit{true}$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.3</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.4</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.3</td></tr>
    </table>

    <table style="border-collapse:collapse; margin:0.5em auto">
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$F$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(R= \mathit{false}\,|\, F)$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(R= \mathit{true}\,|\, F)$</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$\mathit{false}$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.6</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.4</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$\mathit{true}$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.9</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.1</td></tr>
    </table>

    Given this model, calculate the following probabilities:<br>

    &emsp;(i) $P(F= \mathit{true} \,|\, R = \mathit{true}, C= \mathit{none}, W= \mathit{true})$.<br>

    &emsp;(ii) $P(F= \mathit{true} \,|\, R = \mathit{false}, C= \mathit{lots}, W= \mathit{false})$.<br>

    &emsp;(iii) $P(F= \mathit{true} \,|\, R = \mathit{true}, C= \mathit{some}, W= \mathit{false})$.<br>

2.  Derive symbolic expressions for the following probabilities in terms of $\mathbf{P}(R\,|\, F)$, $\mathbf{P}(C\,|\, F)$, $\mathbf{P}(W\,|\, F)$, and $\mathbf{P}(F)$:<br>

    &emsp;(i) $\mathbf{P}(R)$.<br>

    &emsp;(ii) $\mathbf{P}(R\,|\, C,W)$.<br>

    &emsp;(iii) $\mathbf{P}(R,C,W\,|\, F)$.<br>

3.  Comment on the plausibility of the conditional independence assumptions made by the naive Bayes model.<br>

<figure id="fish-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/fish-figure.svg" alt="fish-figure" style="max-width:100%">
  <figcaption><center><b>Figure 1: A naive Bayes model for fishing.</b></center></figcaption>
</figure>
