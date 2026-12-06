**Setup.** The $4\times 3$ world of Chapter 17 (reward $-0.04$ in nonterminal states, $\gamma = 1$, start state $(1,1)$, written $(0,0)$ in the 0-based coordinates of the code). As the policy family I use a tabular softmax: one parameter $\theta_{s,a}$ per state and action, and

$$\pi_\theta(s,a) = \frac{e^{\theta_{s,a}}}{\sum_{a'} e^{\theta_{s,a'}}}\ ,$$

which contains (in the limit) every deterministic policy, including the optimal one, whose value from the start state is $0.705$. The uniformly random policy ($\theta = 0$) has value $-1.587$. Policies are compared by their exact value $\rho(\theta)$ from the start, computed by solving the linear policy-evaluation equations, which the learning algorithms do not see.

```python
import random
import numpy as np

ACTS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
STATES = [(x, y) for x in range(4) for y in range(3) if (x, y) != (1, 1)]
TERMINALS = {(3, 2): 1.0, (3, 1): -1.0}
R = {s: TERMINALS.get(s, -0.04) for s in STATES}
NONTERM = [s for s in STATES if s not in TERMINALS]
IDX = {s: i for i, s in enumerate(NONTERM)}

def go(s, d):
    t = (s[0] + d[0], s[1] + d[1])
    return t if t in STATES else s

def pi_probs(theta, s):
    e = np.exp(theta[IDX[s]] - theta[IDX[s]].max())
    return e / e.sum()

def episode(theta, rng, start=(0, 0), max_len=100):
    """One trial; all randomness (action choice and slips) comes from rng."""
    s, trajectory = start, []
    for _ in range(max_len):
        a = int(np.searchsorted(np.cumsum(pi_probs(theta, s)), rng.random() * 0.999999))
        u, d = rng.random(), ACTS[a]
        s1 = go(s, d) if u < 0.8 else go(s, (-d[1], d[0])) if u < 0.9 else go(s, (d[1], -d[0]))
        trajectory.append((s, a, R[s]))
        s = s1
        if s in TERMINALS:
            trajectory.append((s, None, R[s]))
            break
    return trajectory

def reinforce(n_episodes=3000, alpha=0.05, seed=0):
    rng, theta = random.Random(seed), np.zeros((len(NONTERM), 4))
    for _ in range(n_episodes):
        traj = episode(theta, rng)
        returns = np.cumsum([r for _, _, r in traj][::-1])[::-1]   # reward-to-go
        for (s, a, _), G in zip(traj, returns):
            if a is not None:
                grad = -pi_probs(theta, s)
                grad[a] += 1                          # gradient of log pi(s, a)
                theta[IDX[s]] += alpha * G * grad
    return theta

def pegasus(m=30, iters=300, step=1.0, seed=0):
    """Fix m scenarios (random seeds): the value estimate becomes a deterministic
    function of theta, optimized here by random-perturbation hill climbing."""
    def value(theta):
        return np.mean([sum(r for _, _, r in episode(theta, random.Random(sd)))
                        for sd in range(1000, 1000 + m)])
    rng, theta = np.random.default_rng(seed), np.zeros((len(NONTERM), 4))
    v = value(theta)
    for _ in range(iters):
        cand = theta + step * rng.standard_normal(theta.shape)
        vc = value(cand)
        if vc > v:
            theta, v = cand, vc
    return theta
```

**Results** (3 runs of each; exact value $\rho$ of the learned policy from the start state):

| method | trials used | $\rho$ after learning |
|---|---|---|
| REINFORCE, $\alpha = 0.05$ | 300 | 0.43, 0.57, 0.50 |
| REINFORCE, $\alpha = 0.05$ | 3000 | 0.675, 0.676, 0.683 |
| PEGASUS, $m = 5$ scenarios, 300 iterations | 1500 | 0.44, 0.13, 0.36 |
| PEGASUS, $m = 30$ scenarios, 300 iterations | 9000 | 0.62, 0.30, 0.66 |

**Comments.**

- REINFORCE improves steadily and reliably, and after 3000 trials it is within 0.03 of the optimal value; its remaining gap is due to the policy still being slightly stochastic, since the softmax only approaches a deterministic policy as the parameters grow. Its gradient estimates are very noisy (the return of a whole trial multiplies every step's gradient), so a small learning rate and many trials are needed; a baseline (e.g., subtracting the average return) would reduce the variance.
- PEGASUS turns the noisy value estimate into a deterministic function of $\theta$, so two policies are compared on exactly the same scenarios and the comparison is not swamped by noise; this makes direct policy search (here a crude random hill climbing) possible at all. Its weakness shows clearly with few scenarios: with $m = 5$ the policies found score 0.75 to 0.77 on their own scenarios (more than the optimal 0.705, i.e., they exploit lucky draws) but only 0.13 to 0.44 in reality. With $m = 30$ the overfitting is smaller and the true values are higher, at a cost of 6 times as many simulated trials. The number of scenarios plays the role of the training set size, and the gap between scenario value and true value is the generalization error.
- In this tiny problem REINFORCE (and of course value-based methods such as Q-learning, or simply value iteration with the known model) does better per trial than my PEGASUS search; PEGASUS pays off when one has a simulator whose random numbers can be controlled and a low-dimensional policy family, where its deterministic objective can be optimized by efficient local search or gradient methods, as in the helicopter control of Ng et al.
