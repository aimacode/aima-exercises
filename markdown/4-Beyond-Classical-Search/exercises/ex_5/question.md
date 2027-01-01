

The AND-OR-GRAPH-SEARCH algorithm in
Figure <a class="insideBookFigRef" target="_blank" href="https://aimacode.github.io/aima-exercises/figures/and-or-graph-search-algorithm.png">and-or-graph-search-algorithm</a> checks for
repeated states only on the path from the root to the current state.
Suppose that, in addition, the algorithm were to store
<i>every</i> visited state and check against that list. (See BREADTH-FIRST-SEARCH in
Figure <a class="insideBookFigRef" href="#">breadth-first-search-algorithm</a> for an example.)
Determine the information that should be stored and how the algorithm
should use that information when a repeated state is found.
(<i>Hint</i>: You will need to distinguish at least between
states for which a successful subplan was constructed previously and
states for which no subplan could be found.) Explain how to use labels,
as defined in Section <a class="sectionRef" title="" href="#">cyclic-plan-section</a>, to avoid
having multiple copies of subplans.

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/and-or-graph-search-algorithm.png" alt="and-or-graph-search-algorithm" style="max-width:100%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/and-or-graph-search-algorithm.png">and-or-graph-search-algorithm</a></small></figcaption>
</figure>

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/breadth-first-search-algorithm.svg" alt="breadth-first-search-algorithm" style="max-width:100%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/breadth-first-search-algorithm.svg">breadth-first-search-algorithm</a></small></figcaption>
</figure>
