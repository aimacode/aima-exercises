

Consider the $101 \times 3$ world shown in
Figure <a class="insideExercisesFigRef"  href="#grid-mdp-figure">grid-mdp-figure</a>(b). In the start state the agent
has a choice of two deterministic actions, <i>Up</i> or
<i>Down</i>, but in the other states the agent has one
deterministic action, <i>Right</i>. Assuming a discounted reward
function, for what values of the discount $\gamma$ should the agent
choose <i>Up</i> and for which <i>Down</i>? Compute the
utility of each action as a function of $\gamma$. (Note that this simple
example actually reflects many real-world situations in which one must
weigh the value of an immediate action versus the potential continual
long-term consequences, such as choosing to dump pollutants into a
lake.)

<figure>
  <img src="https://aimacode.github.io/aima-exercises/figures/grid-mdp-figure.svg" alt="grid-mdp-figure" id="grid-mdp-figure" style="width:100%">
  <figcaption><center><b>(a) $3 \times 3$ world for Exercise <a class="exerciseRef" href="{{ site.baseurl }}/complex-decisions-exercises/ex_10/">3x3-mdp-exercise</a>. The reward for each state is indicated. The upper right square is a terminal state. (b) $101 \times 3$ world for Exercise <a class="exerciseRef" href="{{ site.baseurl }}/complex-decisions-exercises/ex_11/">101x3-mdp-exercise</a> (omitting 93 identical columns in the middle).
  The start state has reward 0.</b></center></figcaption>
</figure>
