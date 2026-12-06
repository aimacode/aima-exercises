In the $4\times3$ world each action moves the agent in the intended direction with probability 0.8 and at right angles with probability 0.1 each, and a move into a wall or into the obstacle at (2,2) leaves the agent where it is. Both terminal states (4,3) and (4,2) are treated as absorbing: once the agent enters one of them, the remaining actions have no effect.

Let $\mathbf{b}_k$ be the distribution of the state after $k$ actions, with $\mathbf{b}_0$ concentrated on (1,1); one has

$$b_{k+1}(s') = \sum_s P(s' \mid s, a_{k+1})\, b_k(s) ,$$

which after the first $Right$ gives (2,1) 0.8, (1,1) 0.1 (the slip downwards bumps into the wall) and (1,2) 0.1, and after the second $Right$ gives (3,1) 0.64, (2,1) 0.24, (1,2) 0.09, (1,1) 0.02 and (1,3) 0.01. Carrying the computation through the five actions (the probabilities are multiples of $10^{-5}$, and therefore the values below are exact) gives

| state | (1,1) | (1,2) | (1,3) | (2,1) | (2,3) | (3,1) | (3,2) | (3,3) | (4,1) | (4,2) | (4,3) |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| probability | 0.00854 | 0.01076 | 0.08260 | 0.06883 | 0.01810 | 0.01547 | 0.06720 | 0.21130 | 0.01344 | 0.49856 | 0.00520 |

Every square except the obstacle can thus be reached. The most likely outcome is the terminal (4,2) with reward $-1$, entered with probability 0.49856, since the intended path runs along the bottom row to (4,1) and then goes $Up$ into it. On the contrary, the terminal (4,3) is reached only with probability 0.0052, since it can be entered only from (3,3), where the agent is after four actions with probability 0.052, by a slip to the right during the last $Up$.

This computation is the prediction task for a hidden Markov model,

$$\mathbf{P}(\mathbf{X}_{t+k+1} \mid \mathbf{e}_{1:t}) = \sum_{\mathbf{x}_{t+k}} \mathbf{P}(\mathbf{X}_{t+k+1} \mid \mathbf{x}_{t+k})\, P(\mathbf{x}_{t+k} \mid \mathbf{e}_{1:t}) ,$$

i.e., the forward recursion without the update by the sensor model, since the agent receives no percept while it executes the sequence. Its only difference from an HMM is that the transition model of each step is the one selected by the action taken at that step, and hence the result is the initial distribution multiplied by five (in general different) transition matrices.
