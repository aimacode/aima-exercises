Pruning a node means not evaluating it, while still being sure of the value of the root. That requires a bound showing that the unevaluated part cannot change the result.

**a.** No. In a max tree the root value is the largest leaf. Whatever leaves have been seen, an unseen leaf may be larger than all of them, and then it is the root value; so every leaf must be evaluated.

**b.** No. An unseen leaf below a chance node (all probabilities are nonzero) can take any finite value, so it can make the expected value of its chance node, and hence the value of the root, arbitrarily large or small.

**c.** No. Nonnegativity gives only a lower bound, and in a max tree a lower bound never shows that an unseen leaf is irrelevant: as in (a), it may be the largest.

**d.** No. To prune below a chance node one needs an upper bound on its value (to show it is worse than an alternative already found); with values only bounded below, an unseen leaf can still make the chance node arbitrarily valuable.

**e.** Yes. Once a leaf with value $1$, the maximum possible, has been found, no other leaf can exceed it and the rest of the tree can be pruned. For example, a root with leaves $1, 0.3, 0.7$, evaluated left to right: the second and third need not be evaluated.

**f.** Yes. With values in $[0,1]$, a partially evaluated chance node has both bounds: the seen outcomes contribute their values, the unseen ones at least $0$ and at most $1$. Example: the root (max) has two chance nodes; the first has value $0.9$. The second has two outcomes with probability $0.5$ each; the first outcome gives $0.2$, so the second chance node is worth at most $0.5 \cdot 0.2 + 0.5 \cdot 1 = 0.6 < 0.9$, and its second outcome can be pruned.

**g.** (ii) **Highest probability first.** The uncertainty left at a chance node is the total probability of the outcomes not yet evaluated (its value is known within an interval of width equal to that probability, when the values lie in $[0,1]$). Evaluating the most likely outcomes first narrows that interval fastest, so the bound can show earlier that the node is worse than the best alternative.
