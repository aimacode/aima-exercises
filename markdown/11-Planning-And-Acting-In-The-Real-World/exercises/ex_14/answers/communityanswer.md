**Problem description.** Fluents: $Dehydrated$, $Disease$ ($D$ is present), $SideEffect$.

- Initial belief state: $(Dehydrated \land \lnot Disease) \lor (\lnot Dehydrated \land Disease)$, and $\lnot SideEffect$.
- $Action(Drink$, PRECOND: none, EFFECT: $\lnot Dehydrated)$
- $Action(Medicate$, PRECOND: none, EFFECT: $\lnot Disease \land$ **when** $Dehydrated$: $SideEffect)$
- Goal: $\lnot Dehydrated \land \lnot Disease \land \lnot SideEffect$.

**Sensorless plan.** $[Drink, Medicate]$. The relevant worlds are the two in the initial belief state, $W_1 = \{Dehydrated, \lnot Disease\}$ and $W_2 = \{\lnot Dehydrated, Disease\}$ (both with $\lnot SideEffect$):

```
           Drink                            Medicate
W1: {Dehydrated, ~Disease}  ---->  {~Dehydrated, ~Disease}  ---->  {~Dehydrated, ~Disease, ~SideEffect}
W2: {~Dehydrated, Disease}  ---->  {~Dehydrated,  Disease}  ---->  {~Dehydrated, ~Disease, ~SideEffect}
```

In belief-state terms: $\{W_1, W_2\} \xrightarrow{Drink} \{\lnot Dehydrated\} \xrightarrow{Medicate} \{\lnot Dehydrated \land \lnot Disease \land \lnot SideEffect\}$, a single world satisfying the goal.

The order matters: $[Medicate, Drink]$ fails in $W_1$, where the patient is dehydrated when medicated and gets the side effect, and neither action alone works ($Drink$ leaves $W_2$ with the disease, $Medicate$ alone gives the side effect in $W_1$ and leaves it dehydrated).
