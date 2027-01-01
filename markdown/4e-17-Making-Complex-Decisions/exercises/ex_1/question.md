

In this exercise we explore the application of UCT to Tetris.<br>

1.  Create an implementation of the Tetris MDP as described in Figure <a class="insideBookFigRef" title="" href="#">tetris-figure</a>. Each action simply places the current piece in any reachable location and orientation.<br>

<figure class="citedfig" style="text-align:center">
  <img src="https://aimacode.github.io/aima-exercises/figures/tetris-figure.svg" alt="tetris-figure" style="max-width:70%">
  <figcaption><small>Figure <a class="insideBookFigRef" href="https://aimacode.github.io/aima-exercises/figures/tetris-figure.svg">tetris-figure</a></small></figcaption>
</figure>

2.  Estimate the reward for a purely random policy by running rollouts.<br>

3.  Implement a version of UCT (Section <a class="sectionRef" title="" href="#">mcts-section</a>) suitable for MDPs.<br>

4.  Apply your algorithm to Tetris and measure its performance as a function of the number of rollouts per move, assuming a purely random policy for rollouts and a value $C= \sqrt{2}$ for the parameter that controls the exploration/exploitation tradeoff.<br>

5.  Come up with a better rollout policy and measure its performance as a function of the number of rollouts and CPU time.
