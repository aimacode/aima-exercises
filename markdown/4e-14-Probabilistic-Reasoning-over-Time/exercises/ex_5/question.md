

Recall that for a standard HMM the prediction step and the update step of filtering are of the respective forms:<br>

<ul>
  <li style="list-style:none">
    $P(X_t \mid e_{1:t-1}) = \sum_{x_{t-1}} P(X_t \mid x_{t-1}) P(x_{t-1} \mid e_{1:t-1})$
  </li>
  <li style="list-style:none">
    $P(X_t \mid e_{1:t}) \propto P(X_t \mid e_{1:t-1}) P(e_t \mid x_t)$
  </li>
</ul>

We now consider the following two HMM-like models:<br>

<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:center"><div style="display:inline-block; vertical-align:top; width:40%"> <div style="text-align:center"> <img src="https://aimacode.github.io/aima-exercises/figures/14-ELPS-1.svg" alt="14-ELPS-1" style="max-width:100%"> </div> </div></td><td style="padding:2px 8px; text-align:center">$\cdots$</td><td style="padding:2px 8px; text-align:center"><div style="display:inline-block; vertical-align:top; width:40%"> <div style="text-align:center"> <img src="https://aimacode.github.io/aima-exercises/figures/14-ELPS-2.svg" alt="14-ELPS-2" style="max-width:100%"> </div> </div></td><td style="padding:2px 8px; text-align:center">$\cdots$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center">(i)</td><td style="padding:2px 8px; text-align:center"></td><td style="padding:2px 8px; text-align:center">(ii)</td><td style="padding:2px 8px; text-align:center"></td></tr>
</table>

For each of the two models, derive the modified prediction step and the modified update step that correctly compute the beliefs from the quantities that are available in the Bayes' Net.
