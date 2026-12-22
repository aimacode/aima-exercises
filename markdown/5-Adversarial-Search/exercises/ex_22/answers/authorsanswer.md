**a.** No pruning. In a max tree, the value of the root is the value of the best leaf. Any unseen leaf might be the best, so we have to see them all.

**b.** No pruning. An unseen leaf might have a value arbitrarily higher or lower than any other leaf, which (assuming non-zero outcome probabilities) means that there is no bound on the value of any incompletely expanded chance or max node.

**c.** No pruning. Same argument as in (a).

**d.** No pruning. Nonnegative values allow *lower* bounds on the values of chance nodes, but a lower bound does not allow any pruning.

**e.** Yes. If the first successor has value 1, the root has value 1 and all remaining successors can be pruned.

**f.** Yes. Suppose the first action at the root has value 0.6, and the first outcome of the second action has probability 0.5 and value 0; then all other outcomes of the second action can be pruned.

**g.** (ii) Highest probability first. This gives the strongest bound on the value of the node, all other things being equal.
