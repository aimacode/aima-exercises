Since every HLA has a single refinement, the HLA stands for one fixed sequence of primitive actions $a_1,\ldots,a_n$, obtained by recursively replacing each HLA by its refinement (the hierarchy is assumed not to be recursive, otherwise the sequence would be infinite). The HLA can be executed in a state iff the sequence can, and its effect is the net effect of the sequence. Both are computed in one pass, keeping the set $Pre$ of literals that must hold initially and the set $Eff$ of literals made true by the actions so far:

1. Start with $Pre = Eff = \emptyset$.
2. For $i = 1,\ldots,n$:
   - for each precondition $\ell$ of $a_i$: if $\ell \in Eff$ it is supplied by an earlier action and nothing is needed; if $\lnot\ell \in Eff$ the sequence can never be executed; otherwise add $\ell$ to $Pre$ (if $\lnot\ell \in Pre$ the sequence can never be executed);
   - for each effect $e$ of $a_i$: remove $\lnot e$ from $Eff$ and add $e$.
3. The HLA has PRECOND $Pre$ and EFFECT $Eff$.

A literal of $Pre$ that is not changed by any action holds at the end too, but it does not need to be listed among the effects, since the action-schema semantics leaves it unchanged. With variables, the same procedure works on the sequence of action schemas, as long as the arguments are those fixed by the refinement.

```python
def refine(hla, hierarchy):
    """Flatten an HLA into its primitive actions (one refinement each)."""
    if hla not in hierarchy:
        return [hla]
    return [p for step in hierarchy[hla] for p in refine(step, hierarchy)]

def negate(lit):
    return lit[1:] if lit.startswith('~') else '~' + lit

def hla_schema(hla, hierarchy, precond, effect):
    """precond, effect: dicts from primitive action to a set of literals."""
    pre, eff = set(), set()
    for a in refine(hla, hierarchy):
        for l in precond[a]:
            if l in eff:
                continue
            if negate(l) in eff or negate(l) in pre:
                return None  # never executable
            pre.add(l)
        for e in effect[a]:
            eff.discard(negate(e))
            eff.add(e)
    return pre, eff
```
