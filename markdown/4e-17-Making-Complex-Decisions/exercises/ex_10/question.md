

At each step in a <b>selection problem</b> (Section 17.3.4), an agent samples from one of $k$ arms and obtains some information about the true utility of that arm. Selection problems differ from bandit problems in two ways: (1) the cost $c$ of each sample is fixed, independent of the value of the arm, and (2) at some point the agent must stop sampling and commit to one of the arms. Let $\mu_i$ be the true utility of arm $i$ and let $e_1,\ldots,e_N$ be the evidence obtained in the first $N$ samples, after which the agent stops and commits. Then the agent's overall expected utility, assuming it commits to what appears to be the best arm, is given by<br>

$$E[-cN + \max_i E[\mu_i\,|\, e_1,\ldots,e_N]]\ .$$

For parts (a&ndash;d) we will assume that the arms are Bernoulli arms, i.e., each sample returns 0 or 1 and the true utility $\mu_i$ is the probability that the arm returns a 1 on any given sample. The agent is assumed to have a prior probability $P_i(\mu_i)$ for each arm.<br>

1.  Give a precise formulation of the Bernoulli selection problem as an undiscounted MDP $M$ with countably many states.<br>

2.  Because the state space of $M$ is unbounded, some policies can keep sampling forever. A policy $\pi$ that samples forever with finite probability (bounded away from zero) incurs infinite expected cost $cN$. Explain why an optimal policy for $M$ stops with probability 1.<br>

3.  Give an explicit upper bound on the expected number of samples taken by an optimal policy.<br>

4.  Consider the two-armed selection problem where the agent knows that $\mu_1= 1/2$ and that $\mu_2= 1/3$ or $2/3$ with equal probability. Give a qualitative description of the optimal policy for this problem and show that it is <i>possible</i> for the optimal policy to keep sampling forever without ever committing to one arm or the other. Explain how this result is consistent with your answers in (b) and (c).<br>

5.  Now consider a selection problem with three <i>deterministic</i> arms that always return a fixed amount. (Such arms need be sampled at most once!) The agent knows that $\mu_1= -1.5$ or $+1.5$ with equal probability, $\mu_2= 0.25$ or $+1.75$ with equal probability, and $\mu_3= \lambda$. There are three possible actions: sample arm 1, sample arm 2, and stop. Formulate and solve the corresponding MDP and plot the $Q$-value of each action as a function of $\lambda$ for $\lambda\in[-2,+2]$. Show that the optimal choice between arms 1 and 2 can change depending on the value of $\lambda$, and hence that there is no index function for this problem.
