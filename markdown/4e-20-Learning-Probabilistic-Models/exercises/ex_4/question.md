

Stoplights $S_1$ and $S_2$ can each be in one of two states: green ($g$) or red ($r$). Additionally, the machinery behind both stoplights ($W$) can be in one of two states: working ($w$) or broken ($b$). We collect data by observing the stoplights and the state of their machinery on seven different days. Here is a Naïve Bayes graphical model for the stoplights:<br>

<div style="display:inline-block; vertical-align:top; width:55%">
<b>Data:</b><br>

<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">Day</td><td style="padding:2px 8px; text-align:center; border-top:1px solid">$S_1$</td><td style="padding:2px 8px; text-align:center; border-top:1px solid">$S_2$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$W$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$1$</td><td style="padding:2px 8px; text-align:center; border-top:1px solid">$g$</td><td style="padding:2px 8px; text-align:center; border-top:1px solid">$r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$w$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid">$2$</td><td style="padding:2px 8px; text-align:center">$g$</td><td style="padding:2px 8px; text-align:center">$r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">$w$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid">$3$</td><td style="padding:2px 8px; text-align:center">$g$</td><td style="padding:2px 8px; text-align:center">$r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">$w$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid">$4$</td><td style="padding:2px 8px; text-align:center">$r$</td><td style="padding:2px 8px; text-align:center">$g$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">$w$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid">$5$</td><td style="padding:2px 8px; text-align:center">$r$</td><td style="padding:2px 8px; text-align:center">$g$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">$w$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid">$6$</td><td style="padding:2px 8px; text-align:center">$r$</td><td style="padding:2px 8px; text-align:center">$g$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">$w$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-bottom:1px solid">$7$</td><td style="padding:2px 8px; text-align:center; border-bottom:1px solid">$r$</td><td style="padding:2px 8px; text-align:center; border-bottom:1px solid">$r$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">$b$</td></tr>
</table>
</div>

<div style="display:inline-block; vertical-align:top; width:45%">
<b>Model:</b> <img src="https://aimacode.github.io/aima-exercises/figures/20-STOP-1.svg" alt="20-STOP-1" style="max-width:100%">
</div>

1.  Write the probability tables for $P(W)$, $P(S_1|W)$, $P(S_2|W)$ with the naive Bayes joint distribution that assigns highest probability to the data we observed.<br>

2.  What's the posterior probability $P(W=b | S_1=r, S_2=r)$?<br>

3.  Instead of Naïve Bayes, we use the following graphical model and fill in probability tables with estimates that assign highest probability to the data we observed:<br>

    <div style="text-align:center">
    <img src="https://aimacode.github.io/aima-exercises/figures/20-STOP-2.svg" alt="20-STOP-2" style="max-width:100%">
    </div>

    &emsp;(i) What's the posterior probability $P(W=b | S_1=r, S_2=r)$? (Hint: you should not have to do a lot of work.)<br>

    &emsp;(ii) What is it about the problem that makes the second graphical model more suitable than the first?
