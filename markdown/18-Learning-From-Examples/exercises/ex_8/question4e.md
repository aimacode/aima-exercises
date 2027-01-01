

Consider the following data set comprised of three binary input attributes ($A_1, A_2$, and $A_3$) and one binary output:<br>

<table style="border-collapse:collapse; margin:0.5em auto">
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid"><b>Example</b></td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$A_1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$A_2$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">$A_3$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">Output $y$</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-top:1px solid">$\mathbf{x}_1$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-top:1px solid">0</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid">$\mathbf{x}_2$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">0</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid">$\mathbf{x}_3$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">0</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid">$\mathbf{x}_4$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid">1</td></tr>
  <tr><td style="padding:2px 8px; text-align:center; border-left:1px solid; border-right:1px solid; border-bottom:1px solid">$\mathbf{x}_5$</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">1</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">0</td><td style="padding:2px 8px; text-align:center; border-right:1px solid; border-bottom:1px solid">1</td></tr>
</table>

Use the algorithm in Figure <a class="insideBookFigRef" title="" href="#">DTL-algorithm</a> (page <a class="pageRef" title="" href="#">DTL-algorithm</a>) to learn a decision tree for these data. Show the computations made to determine the attribute to split at each node.

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/DTL-algorithm.png" alt="DTL-algorithm" style="max-width:100%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/DTL-algorithm.png">DTL-algorithm</a></small></figcaption>
</figure>
