Let $V(n)$ be the expectiminimax value of node $n$ with the original leaf values, and $V'(n)$ the value with the leaf values transformed by $x \mapsto ax+b$, $a>0$. I show by induction on the height of $n$ that $V'(n) = a V(n) + b$ for every node.

- **Leaf:** $V'(n) = aV(n) + b$ by definition.
- **MAX node:** $V'(n) = \max_c V'(c) = \max_c \,(aV(c) + b) = a \max_c V(c) + b = aV(n) + b$, because $x \mapsto ax + b$ is strictly increasing for $a>0$ and so preserves the maximum.
- **MIN node:** the same with $\min$.
- **Chance node:** with outcome probabilities $P(c)$ summing to $1$,

$$V'(n) = \sum_c P(c)\,(aV(c) + b) = a \sum_c P(c) V(c) + b \sum_c P(c) = aV(n) + b.$$

At the root MAX chooses the child $c$ maximizing $V'(c) = aV(c) + b$; since this is a strictly increasing function of $V(c)$, the maximizing child is the same as with the original values, and the choice of move is unchanged (ties included). The same holds at every node, so the whole strategy is unchanged.

The argument needs the transformation to be linear: an increasing but nonlinear transformation preserves the order of the leaves (so plain minimax is unaffected) but not the order of expected values, and can change the decisions in a tree with chance nodes.
