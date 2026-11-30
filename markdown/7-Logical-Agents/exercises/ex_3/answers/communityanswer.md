**a.** A recursive evaluation over the syntax tree, with sentences as aima-python `Expr` objects and the model as a dict from symbols to booleans. Each subsentence is evaluated at most once, so the time is linear in the size of $s$.

```python
def pl_true(s, m):
    """True iff sentence s is true in the complete model m."""
    if s in (True, False):
        return s
    op, args = s.op, s.args
    if is_prop_symbol(op):
        return m[s]
    if op == '~':
        return not pl_true(args[0], m)
    if op == '&':
        return all(pl_true(a, m) for a in args)
    if op == '|':
        return any(pl_true(a, m) for a in args)
    p, q = args
    if op == '==>':
        return not pl_true(p, m) or pl_true(q, m)
    if op == '<==':
        return pl_true(p, m) or not pl_true(q, m)
    if op == '<=>':
        return pl_true(p, m) == pl_true(q, m)
    if op == '^':
        return pl_true(p, m) != pl_true(q, m)
    raise ValueError('illegal operator in sentence: ' + str(s))
```

**b.** With $Q$ unassigned:

- $P \lor Q$ is true when $P = true$;
- $P \land Q$ is false when $P = false$;
- $P \Rightarrow Q$ is true when $P = false$.

**c.** Take the partial model that assigns nothing. A sentence $s$ has truth value $true$ in it exactly when $s$ is true in every completion, i.e., when $s$ is valid, and value $false$ exactly when $s$ is unsatisfiable. Deciding validity is coNP-complete and deciding unsatisfiability is coNP-complete as well, so no polynomial-time algorithm determines the truth value of a sentence in a partial model in general, unless P = NP.

**d.** Use three values, $true$, $false$ and unknown (`None`), and propagate them bottom-up:

- $\lnot$ of unknown is unknown;
- a conjunction is $false$ if some conjunct is $false$, otherwise unknown if some conjunct is unknown, otherwise $true$; a disjunction dually;
- $P \Rightarrow Q$ is evaluated as $\lnot P \lor Q$;
- $P \Leftrightarrow Q$ and $P \oplus Q$ are unknown if either side is unknown.

This is what `pl_true` in aima-python's `logic.py` does: it keeps the same recursion and is still linear. Sentences whose truth it misses, with $P$ unassigned: $P \lor \lnot P$ (true), $P \land \lnot P$ (false), $P \Leftrightarrow P$ (true). In each case both children evaluate to unknown, and the algorithm does not notice that they are related.

**e.** TT-Entails? enumerates all $2^n$ models and evaluates KB and $\alpha$ only on complete ones. With the modified algorithm TT-Check-All can evaluate the KB at every internal node: if the KB is already $false$ under the partial assignment, no model below that node can be a model of the KB, and the whole subtree is skipped (likewise if $\alpha$ is already $true$). The extra cost is one linear evaluation per internal node, i.e., at most about twice the work of the unmodified algorithm, since a binary tree has fewer internal nodes than leaves. The saving can be exponential when the KB contains short clauses over the symbols enumerated first (e.g., facts and percepts of a wumpus KB), because a falsified clause cuts off a subtree of $2^k$ leaves. In the worst case (e.g., a KB that is never falsified before all symbols are assigned) nothing is pruned and the time is still $O(2^n)$; since entailment is coNP-complete, no change of this kind can remove the exponential worst case.
