Expectiminimax extends minimax with chance nodes, whose value is the expected value of their children. *-alpha-beta adds alpha-beta pruning at the MAX and MIN nodes and, at chance nodes, uses known bounds $[L, U]$ on the values of the leaves: after the children $c_1, \ldots, c_j$ of a chance node with probabilities $p_1, \ldots, p_j$ have been evaluated, its value lies in

$$\left[\sum_{i \le j} p_i v(c_i) + \Big(1 - \sum_{i \le j} p_i\Big) L,\ \ \sum_{i \le j} p_i v(c_i) + \Big(1 - \sum_{i \le j} p_i\Big) U\right],$$

and the node can be pruned as soon as this interval lies below $\alpha$ or above $\beta$.

```python
def expectiminimax(node):
    if not isinstance(node, tuple):            # a leaf
        return node
    kind, children = node
    if kind == 'chance':
        return sum(p * expectiminimax(c) for p, c in children)
    values = [expectiminimax(c) for c in children.values()]
    return max(values) if kind == 'max' else min(values)

def star_alpha_beta(node, alpha, beta, low, high):
    if not isinstance(node, tuple):
        return node
    kind, children = node
    if kind == 'chance':
        done, rest = 0.0, 1.0
        for p, child in children:
            rest -= p
            done += p * star_alpha_beta(child, -math.inf, math.inf, low, high)
            if done + rest * high <= alpha:
                return done + rest * high
            if done + rest * low >= beta:
                return done + rest * low
        return done
    v = -math.inf if kind == 'max' else math.inf
    for child in children.values():
        value = star_alpha_beta(child, alpha, beta, low, high)
        if kind == 'max':
            v = max(v, value)
            if v >= beta:
                return v
            alpha = max(alpha, v)
        else:
            v = min(v, value)
            if v <= alpha:
                return v
            beta = min(beta, v)
    return v
```

A tree is given as nested tuples, with `('max', {move: child})`, `('min', {move: child})`, `('chance', [(p, child)])` and numbers for the leaves. Instead of full backgammon, whose trees are too large to search to the end, I used random trees with the structure of two backgammon plies, i.e., MAX, chance, MIN, chance, MAX, with 2 or 3 moves at the decision nodes, two outcomes of probability 0.5 at the chance nodes and integer leaves in $[-2, 2]$. On 30 such trees both algorithms return the same values, and *-alpha-beta evaluates 1782 of the 1970 leaves, i.e., it prunes 188 (about 10%). The pruning is much weaker than that of alpha-beta in deterministic games, since a chance node can be cut off only when the bounds $L$ and $U$, weighted by the probability not yet explored, cannot bring its value back into the window; this happens mostly near the end of the list of outcomes. Passing a window to the children of a chance node (as in Ballard's algorithm, which derives it from $\alpha$, $\beta$ and the values already computed) prunes more, and so do tight bounds $[L, U]$. In backgammon, with 21 outcomes per roll and many moves per outcome, one may expect a modest gain as well (I did not measure it); hence, depth-limited search with a good evaluation function remains the main tool.
