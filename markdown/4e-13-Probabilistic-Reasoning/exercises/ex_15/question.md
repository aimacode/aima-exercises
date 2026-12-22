

You are given the following conditional distributions that connect the binary variables $W$, $X$, $Y$, $Z$:<br>

<div style="text-align:center">
<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">X</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(X)$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.75</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.25</td></tr>
</table>

<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">X</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">W</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(W|X)$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.4</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.6</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.4</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.6</td></tr>
</table>

<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">X</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">Y</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(Y|X)$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.3</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.7</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.1</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.9</td></tr>
</table>

<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">Z</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">W</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$P(W|Z)$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.2</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.8</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0.8</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid; border-bottom:1px solid">0.2</td></tr>
</table>
</div>

Which of the Bayes nets in Figure 1 can represent a joint distribution that is consistent with these conditional distributions? Of those, which are minimal, in the sense that no edge can be removed while retaining the property?

<figure id="cbdv-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/cbdv-figure.svg" alt="cbdv-figure" style="max-width:100%">
  <figcaption><center><b>Figure 1: Bayes nets for Exercise <a class="exerciseRef" title="" href="#">13.CDBV</a></b></center></figcaption>
</figure>
