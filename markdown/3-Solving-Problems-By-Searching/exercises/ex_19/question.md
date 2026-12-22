

A basic wooden railway set contains the pieces shown in
Figure <a class="insideExercisesFigRef" href="https://aimacode.github.io/aima-exercises/figures/brio.svg">brio-figure</a>. The task is to connect these pieces into a railway that has no
overlapping tracks and no loose ends where a train could run off onto
the floor.<br>

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/brio.svg" alt="brio-figure" style="max-width:70%">
  <figcaption><small>Figure <a class="insideExercisesFigRef" href="https://aimacode.github.io/aima-exercises/figures/brio.svg">brio-figure</a></small></figcaption>
</figure>

1.  Suppose that the pieces fit together <i>exactly</i> with no
    slack. Give a precise formulation of the task as a search problem.<br>

2.  Identify a suitable uninformed search algorithm for this task and
    explain your choice.<br>

3.  Explain why removing any one of the “fork” pieces makes the
    problem unsolvable. <br>

4.  Give an upper bound on the total size of the state space defined by
    your formulation. (<i>Hint</i>: think about the maximum
    branching factor for the construction process and the maximum depth,
    ignoring the problem of overlapping pieces and loose ends. Begin by
    pretending that every piece is unique.)
