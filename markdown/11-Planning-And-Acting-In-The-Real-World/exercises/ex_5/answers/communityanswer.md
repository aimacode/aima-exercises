We represent a set of states by a list of states (each a set of literals), which is exact; a more compact, approximate alternative is described at the end. An angelic description is a list of effect literals of five kinds: $+\ell$ ($\ell$ becomes true), $-\ell$ ($\ell$ becomes false), $\widetilde{+}\ell$ (possibly true), $\widetilde{-}\ell$ (possibly false) and $\widetilde{\pm}\ell$ (possibly true or false). The set of states reachable from a state $s$ according to a description is obtained by applying the certain effects and branching on the possible ones, and the reachable set of a set of states is the union of those of its states. The optimistic and pessimistic sets of a sequence of HLAs are computed by applying, in order, the optimistic and the pessimistic descriptions:

```python
def reach(s, description):
    """The states that the description says are reachable from the state s."""
    states = [set(s)]
    for kind, literal in description:
        options = {'+': [True], '-': [False], '~+': [True, None],
                   '~-': [False, None], '~+-': [True, False]}[kind]
        states = [(t | {literal}) if v is True else (t - {literal}) if v is False else set(t)
                  for t in states for v in options]
    return [frozenset(t) for t in states]

def reachable_sets(initial, sequence):
    """sequence: list of (precondition, optimistic, pessimistic) for the HLAs."""
    optimistic, pessimistic = [frozenset(initial)], [frozenset(initial)]
    for precond, opt, pes in sequence:
        optimistic = {t for s in optimistic if precond <= s for t in reach(s, opt)}
        pessimistic = {t for s in pessimistic if precond <= s for t in reach(s, pes)}
    return optimistic, pessimistic
```

A state of the pessimistic set that does not satisfy the precondition of the next HLA is dropped from the pessimistic set, since that HLA cannot be guaranteed to be applicable there, while in the optimistic set it is dropped because the HLA cannot be applied at all. The sequence surely achieves the goal if the pessimistic set intersects it, and it cannot achieve the goal if the optimistic set does not intersect it.

For example, for the HLA $Go(Home, SFO)$ with precondition $At(Home)$, optimistic description $\widetilde{+}At(SFO), \widetilde{-}At(Home)$ and pessimistic description $\widetilde{+}At(SFO), -At(Home)$, applied to the state $At(Home) \land Have(Cash)$, the optimistic set has 4 states (with $At(SFO)$ true or not, and $At(Home)$ true or not), and the pessimistic set has 2 (with $At(Home)$ false, and $At(SFO)$ true or not). The pessimistic set contains a goal state for $At(SFO)$, and therefore the HLA achieves the goal.

The size of these lists may grow exponentially with the number of possible effects. A compact approximation keeps, for each literal, one of three values (true, false, unknown): a certain effect sets the value, and a possible effect sets it to unknown. This overestimates the optimistic set and also the pessimistic one (which is no longer safe), unless the pessimistic set is represented by an underapproximation, e.g., the conjunction of the literals that are true in all its states.
