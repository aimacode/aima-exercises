

For the Bayes net shown in Figure 1, consider the query $P(A | h)$, and the variable elimination ordering $B, E, C, F, D$.<br>

1.  In the table below fill in the factor generated at each step&mdash;we did the first row for you.<br>

    <table style="border-collapse:collapse; margin:0.5em auto">
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">Variable</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">Factor</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">Current</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid">Eliminated</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">Generated</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">Factors</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">(none)</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">(none)</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(A), P(B), P(C), P(D|A), P(E|B), P(F|C),$</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid"></td><td style="padding:2px 8px; text-align:center; border-right:1px solid"></td><td style="padding:2px 8px; text-align:center; border-right:1px solid">$P(h | D, E, F)$</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$B$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$f_1(E)$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(A), P(C), P(D|A), P(F|C), P(h | D, E, F), f_1(E)$</td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$E$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid"></td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid"></td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$C$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid"></td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid"></td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$F$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid"></td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid"></td></tr>
      <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">$D$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid"></td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid"></td></tr>
    </table>

2.  Which is the largest factor generated? Assuming all variables are binary, how many entries does the corresponding table have?<br>

<figure id="bpah-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/sp12_final_bayes-net-ve.svg" alt="sp12_final_bayes-net-ve" style="width:40%">
  <figcaption><center><b>Figure 1: A Bayes network for Exercise <a class="exerciseRef" title="" href="#">13.BPAH</a>.</b></center></figcaption>
</figure>
