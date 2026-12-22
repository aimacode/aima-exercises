

1.  Indicate whether the following statements are true or false.<br>

    &emsp;(i) Let $A$ be the set of all actions and $S$ the set of states for some MDP. Assuming that $|A| \ll |S|$, one iteration of value iteration is generally faster than one iteration of policy iteration that solves a linear system during policy evaluation.<br>

    &emsp;(ii) For any MDP, changing the discount factor does not affect the optimal policy for the MDP.<br>

    The following problem will take place in various instances of a grid world MDP. Shaded cells represent walls. In all states, the agent has available actions $\uparrow$, $\downarrow$, $\leftarrow$, $\rightarrow$. Performing an action that would transition to an invalid state (outside the grid or into a wall) results in the agent remaining in its original state. In states with an arrow coming out, the agent has an <i>additional</i> action $EXIT$. In the event that the $EXIT$ action is taken, the agent receives the labeled reward and ends the game in the terminal state $T$. Unless otherwise stated, all other transitions receive no reward, and all transitions are deterministic.<br>

    For all parts of the problem, assume that value iteration begins with all states initialized to zero, i.e., $V_0(s) = 0\;\forall s$. <b>Let the discount factor be $\gamma = \frac{1}{2}$ for all following parts</b>.<br>

2.  Suppose that we are performing value iteration on the grid world MDP in Figure 1.<br>

    &emsp;(i) What are the optimal values of A and B?<br>

    &emsp;(ii) After how many iterations $k$ will we have $V_k(s) = V^*(s)$ for all states $s$? If it never occurs, write "never".<br>

    &emsp;(iii) Suppose that we wanted to re-design the reward function. For which of the following new reward functions would the optimal policy <b>remain unchanged</b>? Let $R(s,a,s')$ be the original reward function.<br>

        &emsp;&emsp;(I) $R_1(s,a,s') = 10R(s,a,s')$<br>

        &emsp;&emsp;(II) $R_2(s,a,s') = 1 + R(s,a,s')$<br>

        &emsp;&emsp;(III) $R_3(s,a,s') = R(s,a,s')^2$<br>

        &emsp;&emsp;(IV) $R_4(s,a,s') = -1$<br>

        &emsp;&emsp;(V) None<br>

3.  For the problem in Figure 2, we add a new state in which we can take the $EXIT$ action with a reward of $+x$.<br>

    &emsp;(i) For what values of $x$ is it <i>guaranteed</i> that our optimal policy $\pi^*$ has $\pi^*(C) = \,\,\leftarrow$?<br>

    &emsp;(ii) For what values of $x$ does value iteration take the <b>minimum</b> number of iterations $k$ to converge to $V^*$ for all states? Write $\infty$ and $-\infty$ if there is no upper or lower bound, respectively.<br>

    &emsp;(iii) What is the <b>minimum</b> number of iterations $k$ until $V_k$ has converged to $V^*$ for all states?<br>

<figure id="gmdp-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/sp19_midterm_wilson_mt_fig1.png" alt="sp19_midterm_wilson_mt_fig1" style="width:288px">
  <figcaption><center><b>Figure 1: MDP for Exercise <a class="exerciseRef" title="" href="#">17.GMDP</a>.</b></center></figcaption>
</figure>

<figure id="gmdp-figure-2">
  <img src="https://aimacode.github.io/aima-exercises/figures/sp19_midterm_wilson_mt_fig2.png" alt="sp19_midterm_wilson_mt_fig2" style="width:288px">
  <figcaption><center><b>Figure 2: MDP for Exercise <a class="exerciseRef" title="" href="#">17.GMDP</a>.</b></center></figcaption>
</figure>
