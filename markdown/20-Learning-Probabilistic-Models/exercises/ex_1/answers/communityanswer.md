In the chapter, the five hypotheses give the probability $q_i$ of lime equal to $0, 0.25, 0.5, 0.75, 1$, with prior $(0.1, 0.2, 0.4, 0.2, 0.1)$, and after each candy the posterior is updated by Bayes' rule, $P(h_i|\mathbf{d}) = \alpha\, P(\mathbf{d}|h_i) P(h_i)$, and the prediction is $P(D_{N+1}=lime|\mathbf{d}) = \sum_i q_i P(h_i|\mathbf{d})$. This code generates the data from $h_i$ and computes both curves, which one can plot with matplotlib.

```python
import random

LIME = [0.0, 0.25, 0.5, 0.75, 1.0]
PRIOR = [0.1, 0.2, 0.4, 0.2, 0.1]

def bayesian_learning(data):
    post, history = PRIOR[:], []
    for candy in data:
        post = [p * (q if candy == 'lime' else 1 - q) for p, q in zip(post, LIME)]
        post = [p / sum(post) for p in post]
        history.append((post, sum(p * q for p, q in zip(post, LIME))))
    return history

def candies(i, n, rng):
    return ['lime' if rng.random() < LIME[i] else 'cherry' for _ in range(n)]
```

For $h_1$ the data are all cherry and the curves are deterministic; after $N$ candies $P(h_1|\mathbf{d}) = 0.1 / (0.1 + 0.2 \cdot 0.75^N + 0.4 \cdot 0.5^N + 0.2 \cdot 0.25^N)$, which gives

| $N$ | $P(h_1)$ | $P(h_2)$ | $P(h_3)$ | $P(h_4)$ | $P(lime)$ |
|---|---|---|---|---|---|
| 1 | 0.2 | 0.3 | 0.4 | 0.1 | 0.35 |
| 2 | 0.3077 | 0.3462 | 0.3077 | 0.0385 | 0.2692 |
| 3 | 0.4211 | 0.3553 | 0.2105 | 0.0132 | 0.2039 |
| 5 | 0.6244 | 0.2963 | 0.0780 | 0.0012 | 0.1140 |
| 10 | 0.8956 | 0.1009 | 0.0035 | 0.0000 | 0.0270 |
| 20 | 0.9937 | 0.0063 | 0.0000 | 0.0000 | 0.0016 |

($h_5$ is ruled out by the first cherry). Since both the prior and the values $q_i$ are symmetric, these curves coincide with those of the figure in the chapter with $h_i$ in place of $h_{6-i}$ and $1 - P(lime)$ in place of $P(lime)$. For $h_2$, $h_3$ and $h_4$ the data are random, and so are the curves. In my run (`random.Random(1)`, 100 candies from each hypothesis) the samples have 30, 50 and 78 limes; the true hypothesis is the most probable one from candy 65, 1 and 5 on respectively, and after 100 candies its posterior exceeds 0.99 and the predicted probability of lime is within 0.01 of $q_i$.

Of course, the posterior of the true hypothesis tends to 1 in all cases, as the theory guarantees, but at a speed that depends on how far the neighbouring hypotheses are from it in likelihood. Indeed, the extreme hypotheses $h_1$ and $h_5$ are identified within a few candies, because a single candy of the other flavour eliminates them, while the inner ones need dozens, since the data of $h_2$ (say) are only moderately less likely under $h_3$, which also has twice its prior. Also, the Bayesian prediction is a smooth weighted average of the $q_i$, which moves from the prior prediction $0.5$ to $q_i$ without jumps, and it is reasonable even while the posterior is still spread over several hypotheses.
