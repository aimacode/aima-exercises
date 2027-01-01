

Figure <a class="insideBookFigRef" title="" href="#">information-gathering-algorithm</a> shows a myopic <span style="font-variant:small-caps">Information-Gathering-Agent</span> that chooses the next evidence variable to observe according to the ratio $\mathit{VPI}(E_j) / \mathit{C}(E_j)$, where $\mathit{C}(E_j)$ is the cost of observing $E_j$. The optimal algorithm for the treasure-hunt problem ranks the prospects according to $P(E_j) / \mathit{C}(E_j)$, where $P(E_j)$ is the probability that the treasure is in location $j$.<br>

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/information-gathering-algorithm.svg" alt="information-gathering-algorithm" style="max-width:100%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/information-gathering-algorithm.svg">information-gathering-algorithm</a></small></figcaption>
</figure>

1.  Calculate $\mathit{VPI}(E_j)$, assuming the treasure is valued at $v$.<br>

2.  Determine if the two algorithms give the same behavior for the treasure-hunt problem.<br>

3.  Does the value $v$ matter? Explain how to incorporate it into the treasure-hunt algorithm and give a proof of optimality for the new algorithm.
