**a.** aima-python already provides the geography: `GridMDP` takes the grid as a list of rows of rewards, with `None` for obstacles, plus the list of terminal states, and `gen_grid` builds grids of any size. The simulator only has to sample transitions from the MDP's model and accumulate rewards; the agent sees only the states it visits and the rewards.

```python
import random
import numpy as np
from aima.mdp import GridMDP, expected_utility

class GridEnvironment:
    """Simulates an MDP; changing the geography only means passing another GridMDP."""
    def __init__(self, mdp):
        self.mdp = mdp

    def run(self, policy, start, max_steps=10000):
        s, total = start, 0.0
        for _ in range(max_steps):
            total += self.mdp.R(s)
            if s in self.mdp.terminals:
                break
            outcomes = self.mdp.T(s, policy[s])
            s = random.choices([t for _, t in outcomes], [p for p, _ in outcomes])[0]
        return total
```

**b.** The agent computes its policy offline by policy iteration and then follows it. With $\gamma=1$ the `policy_iteration` of aima-python (which evaluates a policy by 20 sweeps of modified policy iteration) gives only approximate utilities, so for the comparison I evaluate each policy exactly by solving the linear system $\mathbf{U} = \mathbf{R} + \gamma\mathbf{P}_\pi\mathbf{U}$:

```python
def policy_evaluation_exact(pi, mdp):
    states = sorted(mdp.states)
    idx = {s: i for i, s in enumerate(states)}
    A = np.eye(len(states))
    b = np.array([mdp.R(s) for s in states])
    for s in states:
        if s not in mdp.terminals:
            for p, t in mdp.T(s, pi[s]):
                A[idx[s], idx[t]] -= mdp.gamma * p
    U = np.linalg.solve(A, b)
    return {s: U[idx[s]] for s in states}

def policy_iteration_exact(mdp):
    pi = {s: None if s in mdp.terminals else (1, 0) for s in mdp.states}  # a proper initial policy
    while True:
        U = policy_evaluation_exact(pi, mdp)
        unchanged = True
        for s in mdp.states:
            if s not in mdp.terminals:
                a = max(mdp.actions(s), key=lambda a: expected_utility(a, s, U, mdp))
                if expected_utility(a, s, U, mdp) > expected_utility(pi[s], s, U, mdp) + 1e-12:
                    pi[s], unchanged = a, False
        if unchanged:
            return pi, U

mdp = GridMDP([[-0.04, -0.04, -0.04, +1],
               [-0.04, None, -0.04, -1],
               [-0.04, -0.04, -0.04, -0.04]], terminals=[(3, 2), (3, 1)], gamma=1)
pi, U = policy_iteration_exact(mdp)
env = GridEnvironment(mdp)
for s in sorted(mdp.states - set(mdp.terminals)):
    runs = [env.run(pi, s) for _ in range(2000)]
    print(s, round(U[s], 3), round(np.mean(runs), 3), round(np.std(runs) / np.sqrt(len(runs)), 3))
```

(The initial policy must be proper, i.e., reach a terminal state with probability 1, otherwise the system is singular for $\gamma=1$; "always $Right$" is proper in these grids.) With 2000 runs from each start state (book coordinates, (1,1) at the bottom left):

| start | (1,1) | (1,2) | (1,3) | (2,1) | (2,3) | (3,1) | (3,2) | (3,3) | (4,1) |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $U(s)$ | 0.705 | 0.762 | 0.812 | 0.655 | 0.868 | 0.611 | 0.660 | 0.918 | 0.388 |
| average reward | 0.698 | 0.767 | 0.801 | 0.661 | 0.865 | 0.619 | 0.656 | 0.915 | 0.393 |
| standard error | 0.006 | 0.005 | 0.006 | 0.005 | 0.006 | 0.007 | 0.015 | 0.006 | 0.013 |

The utilities are those of the book, and the average total reward agrees with them within about two standard errors in every state, as it should: the utility of a state is by definition the expected total reward of the policy from that state. The single runs vary a lot (each ends with $+1$ or $-1$, minus 0.04 per step), so many runs are needed to see the agreement; the standard error decreases as $1/\sqrt{n}$.

**c.** On $n\times n$ grids with reward $-0.04$, the two terminal states in the top right corner and a few obstacles on the diagonal, the number of policy-iteration steps grew slowly with the size:

| grid | states | iterations |
|:-:|:-:|:-:|
| $4\times4$ | 15 | 4 |
| $8\times8$ | 62 | 5 |
| $12\times12$ | 141 | 7 |
| $16\times16$ | 251 | 8 |
| $24\times24$ | 569 | 10 |
| $32\times32$ | 1014 | 14 |

i.e., roughly proportional to $n$, the distance the information about the terminal rewards has to travel. Each iteration costs $O(|S|^3)$ for the exact evaluation with a dense solver plus $O(|S||A|)$ for the improvement step, so for a grid of side $n$, with $|S|\approx n^2$, the run time grows roughly as $n\cdot n^6 = n^7$ once the linear solve dominates; for small grids the Python loops of the improvement step dominate and the growth looks much milder. Two remedies are standard: a sparse solver (each row of $\mathbf{P}_\pi$ has at most 3 nonzero entries), or modified policy iteration, as in aima-python's `policy_iteration`, which replaces the solve by $k$ sweeps of $O(|S|)$ each.
