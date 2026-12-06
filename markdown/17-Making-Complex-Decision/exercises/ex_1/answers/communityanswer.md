In the $4\times3$ world each action moves in the intended direction with probability 0.8 and at right angles with probability 0.1 each; a move into a wall or into the obstacle at (2,2) leaves the agent where it is. I treat the two terminal states (4,3) and (4,2) as absorbing: once the agent enters one, the remaining actions have no effect.

Let $\mathbf{b}_k$ be the distribution of the state after $k$ actions, with $\mathbf{b}_0$ concentrated on (1,1). Then

$$b_{k+1}(s') = \sum_s P(s' \mid s, a_{k+1})\, b_k(s).$$

After $Up$, $b_1$: (1,2) 0.8, (1,1) 0.1, (2,1) 0.1. After the second $Up$: (1,3) 0.64, (1,2) 0.24, (2,1) 0.09, (1,1) 0.02, (3,1) 0.01; and so on; carrying the computation through the five actions (exactly, the probabilities are multiples of $10^{-5}$) gives

| state | (1,1) | (1,2) | (1,3) | (2,1) | (2,3) | (3,1) | (3,2) | (3,3) | (4,1) | (4,2) | (4,3) |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| probability | 0.02462 | 0.18054 | 0.02524 | 0.02824 | 0.06224 | 0.02627 | 0.04443 | 0.17994 | 0.08672 | 0.01400 | 0.32776 |

So every square except the obstacle can be reached, and the intended destination (4,3) is the most likely, with probability about 0.33. If the terminal states are not absorbing, the values change only slightly: (4,1) 0.08688, (4,2) 0.01368, (4,3) 0.32792.

```python
from collections import defaultdict

def predict(b, action, T):
    """One step of prediction: b'(s') = sum_s P(s' | s, a) b(s)."""
    b1 = defaultdict(float)
    for s, p in b.items():
        for q, s1 in T(s, action):
            b1[s1] += p * q
    return b1
```
where `T(s, a)` returns the list of `(probability, next_state)` pairs, as `GridMDP.T` does in aima-python (the terminal states must be made absorbing by returning `[(1.0, s)]` for them).

This is exactly the prediction task for a hidden Markov model, $\mathbf{P}(\mathbf{X}_{t+k} \mid \mathbf{e}_{1:t}) = \sum_{\mathbf{x}_{t+k-1}} \mathbf{P}(\mathbf{X}_{t+k} \mid \mathbf{x}_{t+k-1}) P(\mathbf{x}_{t+k-1} \mid \mathbf{e}_{1:t})$: the forward recursion without the sensor update, since the agent receives no observations. The only difference is that the transition model at each step is the one selected by the action taken, so the computation is a product of five different transition matrices applied to the initial distribution.
