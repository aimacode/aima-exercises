

Pacman finds himself inside the grid world MDP depicted in Figure 1. Each rectangle represents a possible state. At each state, Pacman can take actions up, down, left or right. If an action moves him into a wall, he will stay in the same state. At states A and B, Pacman can take the exit action to receive the indicated reward and enter the terminal state, E. Note $R(s,a,s') = 0$ otherwise. Once in the terminal state the game is over and no actions can be taken. Let the discount factor $\gamma = \frac{1}{2}$ for this problem, unless otherwise specified.<br>

1.  1.  What is the optimal action at state S?<br>

    2.  How many iterations $k$ will it take before $V_k(S) = V^*(S)$?<br>

    3.  What are all the values that $V_k(S)$ will take on during the entire process of value iteration.<br>

2.  Now Ghost wants to mess with Pacman. She wants to change some of the rules of this grid world so that Pacman does not exit from state A. <b>All subquestions are independent</b> of each other so consider each change on its own.<br>

    1.  First, Ghost wants to change the discount factor. Write a bound on the discount factor that guarantees Pacman exits from B instead of A. Any valid value of $\gamma\in (0,1]$ that satisfies your inequality should cause Pacman to exit from B instead of A.<br>

    2.  Next, Ghost thinks she can change the reward function to accomplish this. Write a bound on the reward from A, $R(A,exit,E)$, that guarantees Pacman exits from B instead of A? Any value of $R(A,exit,E)$ that satisfies your inequality should cause Pacman to exit from B instead of A.<br>

    3.  Ghost came up with a bunch of reward functions, $R'(s,a,s')$. Select the new reward functions that cause Pacman not to exit from state A. Note $R(s,a,s')$ is the original reward function from the problem description so the reward from every state is going to be affected.<br>

        (A) $R'(s,a,s') = 1 + R(s,a,s')$<br>

        (B) $R'(s,a,s') = 100 + R(s,a,s')$<br>

        (C) $R'(s,a,s') = -1 + R(s,a,s')$<br>

        (D) $R'(s,a,s') = -100 + R(s,a,s')$<br>

        (E) $R'(s,a,s') = -R(s,a,s')$<br>

        (F) $R'(s,a,s') = 2R(s,a,s')$<br>

    4.  Ghost realizes she can stop Pacman from exiting from A by adding a certain amount of grids, $x$, in between C and A as depicted in Figure 2. Give a lower bound for $x$ that <b>guarantees</b> Pacman does not exit from A.<br>

3.  Another way that Ghost can mess with Pacman is by choosing parameters such that Pacman's value iteration never converges. Select which reward function and discount factor pairs cause value iteration to never converge.<br>

    (A) $R'(s,a,s') = 100 + R(s,a,s')$ , $\gamma = 0.9$<br>

    (B) $R'(s,a,s') = -100 + R(s,a,s')$ , $\gamma = 0.9$<br>

    (C) $R'(s,a,s') = -1 + R(s,a,s')$ , $\gamma = 1.0$<br>

    (D) $R'(s,a,s') = 1 + R(s,a,s')$ , $\gamma = 1.0$<br>

<figure id="dlr-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/dlr-figure.svg" alt="dlr-figure" style="max-width:100%">
  <figcaption><center><b>Figure 1: MDP for Exercise <a class="exerciseRef" title="" href="#">17.DLR</a>.</b></center></figcaption>
</figure>

<figure id="dlr-figure-2">
  <img src="https://aimacode.github.io/aima-exercises/figures/dlr-figure-2.svg" alt="dlr-figure-2" style="max-width:100%">
  <figcaption><center><b>Figure 2: Second MDP for Exercise <a class="exerciseRef" title="" href="#">17.DLR</a>.</b></center></figcaption>
</figure>
