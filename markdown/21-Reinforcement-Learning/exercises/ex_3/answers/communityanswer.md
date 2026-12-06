**a.** The approximate ADP agent keeps the model update of the passive ADP agent (the counts $N_{sa}$ and $N_{s'|sa}$ and the estimates $P(s' \mid s, a) = N_{s'|sa}/N_{sa}$), and replaces the full policy evaluation after each percept by at most $B$ Bellman updates

$$U(x) \leftarrow R(x) + \gamma \sum_{x'} P(x' \mid x, \pi(x))\, U(x')\ ,$$

taken from a priority queue. The queue is initialized with the state $s$ from which the last transition was made, since its model is the only one that has changed. When a state $x$ is updated and its utility moves by $\Delta(x)$, each predecessor $p$ of $x$ (i.e., each state with $P(x \mid p, \pi(p)) > 0$ in the learned model) is pushed with priority $\Delta(x)\, P(x \mid p, \pi(p))$, a bound on the change that the update of $x$ may cause in $U(p)$. In aima-python this can be written as a subclass of `PassiveADPAgent`:

```python
class PrioritizedSweepingADPAgent(PassiveADPAgent):
    def __init__(self, pi, mdp, budget=5):
        super().__init__(pi, mdp)
        self.budget = budget

    def __call__(self, percept):
        s1, r1 = percept
        mdp, s, a = self.mdp, self.s, self.a
        if s1 not in self.visited:
            self.U[s1] = mdp.reward[s1] = r1
            self.visited.add(s1)
        if s is not None:  # the model update of the ADP agent
            self.Nsa[(s, a)] += 1
            self.Ns1_sa[(s1, s, a)] += 1
            for (t, state, act), n in self.Ns1_sa.items():
                if (state, act) == (s, a):
                    mdp.P[(s, a)][t] = n / self.Nsa[(s, a)]
        queue, updates = [(0.0, s if s is not None else s1)], 0
        while queue and updates < self.budget:
            _, x = heapq.heappop(queue)
            if x in mdp.terminals or not mdp.T(x, self.pi[x]):
                continue
            new = mdp.reward[x] + mdp.gamma * sum(p * self.U.get(t, 0) for p, t in mdp.T(x, self.pi[x]))
            change = abs(new - self.U.get(x, 0))
            self.U[x] = new
            updates += 1
            for (pred, act), dist in list(mdp.P.items()):
                if x in dist and act == self.pi.get(pred):
                    heapq.heappush(queue, (-change * dist[x], pred))
        if s1 in mdp.terminals:
            self.s = self.a = None
        else:
            self.s, self.a = s1, self.pi[s1]
        return self.a
```

**b.** I ran the agent on the $4\times 3$ world of the chapter ($R = -0.04$, $\gamma = 1$) with the optimal policy, on the same 150 trials (seed 3 of Python's `random`) as the full ADP agent. This agent calls `policy_evaluation` after each percept, with 20 sweeps over the known states, i.e., up to about 200 Bellman updates per step instead of $B$. After 150 trials the utilities are

| state | true $U$ | full ADP | $B = 8$ |
|---|---|---|---|
| $(1,1)$ | 0.7053 | 0.7013 | 0.7010 |
| $(1,2)$ | 0.7616 | 0.7579 | 0.7576 |
| $(1,3)$ | 0.8116 | 0.8064 | 0.8062 |
| $(2,3)$ | 0.8678 | 0.8627 | 0.8626 |
| $(3,3)$ | 0.9178 | 0.9136 | 0.9135 |

and therefore, with a budget 25 times smaller, the approximate agent stays within $4 \cdot 10^{-4}$ of the full one. The distance of both from the true values (about 0.005) comes from the estimated model, and the evaluation adds almost nothing to it. Even $B = 1$ ends within about 0.002 of the full agent. Hence, the budget matters early, when the model changes at each step and a single update cannot carry the change of a state back to the states that lead to it. To see this I compared the ordering by $\Delta(x)\,P(x \mid p, \pi(p))$ with a plain first-in first-out (FIFO) queue, measuring the largest gap from the full ADP agent over the five states above after $n$ trials:

| ordering | $B$ | $n = 5$ | $n = 10$ | $n = 20$ | $n = 50$ |
|---|---|---|---|---|---|
| priority | 1 | 0.306 | 0.070 | 0.048 | 0.004 |
| FIFO | 1 | 0.306 | 0.070 | 0.048 | 0.004 |
| priority | 2 | 0.103 | 0.008 | 0.008 | 0.001 |
| FIFO | 2 | 0.125 | 0.038 | 0.029 | 0.003 |
| priority | 4 | 0.008 | 0.011 | 0.003 | 0.001 |
| FIFO | 4 | 0.012 | 0.012 | 0.004 | 0.001 |

With $B = 1$ the two orderings coincide, since the only update is the one of the state just left. With $B = 2$ the priority queue spends its second update on the predecessor that the last change affects most, and its gap after 10 and after 20 trials is 3 to 5 times smaller than with the FIFO queue. With $B = 4$ both orderings already reach most of the states that matter in this small world, and the difference fades. Each push into the priority queue costs a logarithmic factor, which is negligible here against the scan of the model for the predecessors (in a larger state space, a stored list of predecessors per state should replace this scan).
