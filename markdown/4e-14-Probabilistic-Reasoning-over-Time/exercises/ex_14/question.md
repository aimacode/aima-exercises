

Consider the Bayes net obtained by unrolling the DBN in Figure <a class="insideBookFigRef" title="" href="#">vacuum-dbn-figure</a> to time step $t$. Use the conditional independence properties of this network to show that<br>

$$\begin{aligned}& {\mathbf{P}(\mathit{Dirt}_{1,0:t},\ldots,\mathit{Dirt}_{42,0:t}\,|\, \mathit{DirtSensor}_{1:t},\mathit{WallSensor}_{1:t},\mathit{Location}_{1:t})} \\ &\quad = \prod_i \mathbf{P}(\mathit{Dirt}_{i,0:t} \,|\, \mathit{DirtSensor}_{1:t},\mathit{Location}_{1:t})\,. \end{aligned}$$

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/vacuum-dbn-figure.svg" alt="vacuum-dbn-figure" style="max-width:70%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/vacuum-dbn-figure.svg">vacuum-dbn-figure</a></small></figcaption>
</figure>
