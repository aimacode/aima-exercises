The class `DecisionNetwork` of the repository (in `aima/probability.py`) is only a skeleton, since `best_action` returns the action given to the constructor and `get_expected_utility` passes the action to the inference routine as if it were a chance variable. A usable version needs (i) a way to condition the chance nodes on the decision, (ii) the expected utility of an action given the evidence, obtained by summing the utility over the worlds of the chance nodes, and (iii) the value of information of a variable observed before deciding. Since the `BayesNet` of the repository has Boolean nodes only, the simplest way to let the chance nodes depend on a decision with any number of values is (arguably) to keep one Bayes net per action, built by a function `specs(a)` that returns the node specifications with the decision fixed to `a`:

```python
import itertools
from aima.probability import BayesNet, enumerate_all


class DecisionNetwork:
    """A decision network with one decision node: nets[a] is the Bayes net of the
    chance nodes with the decision fixed to a, utility(a, world) the utility node."""

    def __init__(self, actions, specs, utility):
        self.actions, self.utility = actions, utility
        self.nets = {a: BayesNet(specs(a)) for a in actions}

    def expected_utility(self, a, evidence):
        net = self.nets[a]
        hidden = [v for v in net.variables if v not in evidence]
        total = eu = 0.0
        for values in itertools.product((True, False), repeat=len(hidden)):
            world = dict(evidence, **dict(zip(hidden, values)))
            p = enumerate_all(net.variables, world, net)
            total, eu = total + p, eu + p * self.utility(a, world)
        return eu / total

    def best_action(self, evidence=None):
        return max(self.actions, key=lambda a: self.expected_utility(a, evidence or {}))

    def meu(self, evidence=None):
        return self.expected_utility(self.best_action(evidence), evidence or {})

    def vpi(self, var, evidence=None):
        """Value of observing var (not a descendant of the decision) before deciding."""
        evidence = evidence or {}
        net = self.nets[self.actions[0]]
        p_e = enumerate_all(net.variables, evidence, net)
        value = 0.0
        for x in (True, False):
            e = dict(evidence, **{var: x})
            p = enumerate_all(net.variables, e, net) / p_e
            if p > 0:
                value += p * self.meu(e)
        return value - self.meu(evidence)
```

The expected utility enumerates the full assignments of the chance nodes, which is exponential in their number but enough for the small networks of the chapter (a version with variable elimination would compute the posterior of the parents of the utility node only). In `vpi` the distribution of the observed variable is taken from the net of any action, which is correct because a variable observed before the decision cannot be a descendant of it. The method computes $VPI_e(E_j) = \sum_{e_j} P(e_j|e)\,MEU(e, e_j) - MEU(e)$, the definition of the chapter, and repeated calls with the evidence extended by the observations made so far give the myopic information-gathering agent of Figure 16.9.

For the textbook problem of the exercise on Sam,

```python
T, F = True, False
book = DecisionNetwork([True, False],
                       lambda b: [('M', '', 0.9 if b else 0.7),
                                  ('P', 'M', {T: 0.9, F: 0.5} if b else {T: 0.8, F: 0.3})],
                       lambda b, w: 2000 * w['P'] - 100 * b)
```

gives the expected utilities 1620 (buying) and 1300 (not buying). Consider also a drilling problem where oil is present with probability 0.4, drilling gains 30 with oil and loses 20 without, and a survey is positive with probability 0.9 if there is oil and 0.2 if there is not:

```python
oil = DecisionNetwork(['drill', 'pass'],
                      lambda a: [('Oil', '', 0.4), ('Survey', 'Oil', {T: 0.9, F: 0.2})],
                      lambda a, w: (30 if w['Oil'] else -20) if a == 'drill' else 0)
```

here both actions have expected utility 0, while `oil.vpi('Survey')` is 8.4 and `oil.vpi('Oil')` is 12. In fact, a positive survey (probability 0.48) raises the probability of oil to 0.75 and the expected gain of drilling to 17.5, while a negative one lowers it to $0.04/0.52 \approx 0.077$, after which the agent does not drill; hence, $VPI(Survey) = 0.48\times 17.5 = 8.4$, less than the value $0.4\times 30 = 12$ of knowing for certain whether there is oil.
