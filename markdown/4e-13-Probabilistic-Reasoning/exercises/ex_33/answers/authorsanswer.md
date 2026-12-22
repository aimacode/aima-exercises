**a.** The size is $\prod_{X \in \bigcup_{i\in I(Y)} (L_i\cup R_i)} |X|$.

**b.** The problem formulation is as follows:

- State space: a state consists of the current set of factors and a set of variables still to be eliminated.
- Initial state: the set of conditional probability tables from the Bayes net and the set of non-evidence, non-query variables.
- Goal states: any state where the set of variables still to be eliminated is empty.
- Actions: eliminate any variable in the set of variables still to be eliminated.
- Transition model: the new state contains the new factor description that would result from summing out the variable to be eliminated (without actually doing the computation!); and the eliminated variable is removed from the set of variables still to be eliminated.
- Action cost function: the number of entries in the table created by the join step, i.e., $\mathit{size}(\mathit{join}(X, \mathcal{F}))$ for eliminating $X$.

**c.** The admissible heuristics are (i) and (iii). (ii) is not admissible: at a goal state $|\mathcal{F}| \ge 1$ while the remaining cost is 0. The rest might overestimate the size of the table in networks that can efficiently eliminate variable.

**d.** The tree is as follows:

![elmo-answer-search-tree](https://aimacode.github.io/aima-exercises/figures/elmo-answer-search-tree.svg)

There is one optimal plan: the left branch, which first eliminates $A$ and then $B$. Assuming Boolean variables, its cost is $4+4 = 8$ (eliminating $B$ first costs $8+4 = 12$).
