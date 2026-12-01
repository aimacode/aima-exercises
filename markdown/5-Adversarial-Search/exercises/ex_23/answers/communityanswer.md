**a.** No. In a max tree the value of the root is the maximum of all the leaves, and as long as a leaf has not been examined it may be larger than every leaf seen so far, so that no subtree can be discarded.

**b.** No. The value of a chance node is $\sum_i p_i v_i$ with every $p_i > 0$, so an unexamined leaf below it can change its value by an arbitrary amount in either direction; hence no chance node can be shown to be worse than a sibling before all its leaves have been examined, and the value of every max node below a chance node is needed exactly.

**c.** Yes. As soon as a leaf of value 1 is found below a max node, the value of that node is 1 and the remaining children can be pruned. For example, if the root has three leaves with values 1, 0.4 and 0.7, examined in this order, the last two are pruned.

**d.** Yes. After some outcomes of a chance node have been examined, its value is at most the sum of the examined $p_i v_i$ plus 1 times the probability of the outcomes not yet examined. If this upper bound is not larger than the best value already found at the max node above it, the remaining outcomes can be pruned. For example, let the root have two chance children, each with two outcomes of probability 0.5: the first chance node has leaves 0.8 and 0.6 and value 0.7. The first outcome of the second chance node has value 0.2, so its value is at most $0.5 \times 0.2 + 0.5 \times 1 = 0.6 < 0.7$, and its second outcome is pruned. This pruning is different from the one in (c) since it uses the bound on the leaves to bound an average, without any leaf reaching the bound.

**e.** No. Nonnegative leaves give only a lower bound, while pruning below a max node needs an upper bound on the unexamined children; any unexamined leaf may be larger than all the leaves seen so far.

**f.** No, for the same reason: a chance node can be shown to be worse than its sibling only with an upper bound on its value, which cannot be obtained if the leaves are unbounded from above, and the max nodes below the chance nodes need their exact values.

**g.** (ii), highest probability first. The upper bound in (d) is the examined part of the sum plus the bound on the leaves times the remaining probability, and examining the most probable outcomes first reduces the remaining probability, and hence the gap between the bound and the true value, as fast as possible.
