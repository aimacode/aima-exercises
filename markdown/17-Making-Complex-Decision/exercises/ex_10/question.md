Consider the $3 \times 3$ world shown in
Figure <a class="insideExercisesFigRef"  href="#grid-mdp-figure">grid-mdp-figure</a>(a). The transition model is the
same as in the $4\times 3$
Figure <a class="insideBookFigRef" id="insidebookfigref" target="_blank" href="https://aimacode.github.io/aima-exercises/figures/sequential-decision-world-figure.png">sequential-decision-world-figure</a>: 80% of the
time the agent goes in the direction it selects; the rest of the time it
moves at right angles to the intended direction.<br>

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/sequential-decision-world-figure.png" alt="sequential-decision-world-figure" style="max-width:70%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/sequential-decision-world-figure.png">sequential-decision-world-figure</a></small></figcaption>
</figure>

Implement value iteration for this world for each value of $r$ below.
Use discounted rewards with a discount factor of 0.99. Show the policy
obtained in each case. Explain intuitively why the value of $r$ leads to
each policy.<br>

1.  $r = -100$<br>

2.  $r = -3$<br>

3.  $r = 0$<br>

4.  $r = +3$<br>

<figure>
  <img src="https://aimacode.github.io/aima-exercises/figures/grid-mdp-figure.svg" alt="grid-mdp-figure" id="grid-mdp-figure" style="width:100%">
  <figcaption><center><b>(a) $3 \times 3$ world for Exercise <a class="exerciseRef" href="{{ site.baseurl }}/complex-decisions-exercises/ex_10/">3x3-mdp-exercise</a>. The reward for each state is indicated. The upper right square is a terminal state. (b) $101 \times 3$ world for Exercise <a class="exerciseRef" href="{{ site.baseurl }}/complex-decisions-exercises/ex_11/">101x3-mdp-exercise</a> (omitting 93 identical columns in the middle).
  The start state has reward 0.</b></center></figcaption>
</figure>
