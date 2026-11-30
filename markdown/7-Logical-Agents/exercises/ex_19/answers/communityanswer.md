**1.** Each clause $\lnot X_i \lor X_{i+1}$ is a binary constraint between $X_i$ and $X_{i+1}$, so for $n = 4$ the constraint graph is a chain:

```
X1 --- X2 --- X3 --- X4
```

**2.** The clauses say $X_i \Rightarrow X_{i+1}$: once a variable is true, all later ones are true. A solution is therefore a block of $false$ followed by a block of $true$, $X_1 = \cdots = X_k = false$, $X_{k+1} = \cdots = X_n = true$, for $k = 0, \ldots, n$. There are $n + 1$ solutions (5 for $n = 4$).

**3.** Every consistent partial assignment $X_1, \ldots, X_k$ has the same shape ($false$s followed by $true$s), and each extends to a solution (set the rest to $true$), so backtracking never enters a dead-end subtree. A consistent node of depth $k$ is one of $k + 1$ such prefixes, so the search tree has $\sum_{k=0}^{n} (k+1) = (n+1)(n+2)/2$ consistent nodes. At each of them the algorithm tries at most one value that fails immediately ($false$ after a $true$), and each consistency check involves only the constraint with the previous variable, i.e., constant time. The total time is $\Theta(n^2)$ (also the time needed just to write out the $n+1$ solutions of length $n$).

**4.** The two facts are independent sufficient conditions for tractability, and this problem happens to satisfy both: it is a Horn (indeed 2-CNF) formula, and its constraint graph is a tree. Neither implies the other:

- a Horn formula can have a cyclic constraint graph, e.g., $(\lnot A \lor B) \land (\lnot B \lor C) \land (\lnot C \lor A)$, and clauses with three or more literals are not binary constraints at all; forward chaining is still linear;
- a tree-structured problem need not be Horn, e.g., $(X_1 \lor X_2) \land (X_2 \lor X_3)$, and the tree algorithm still solves it in linear time.

The connection is in the method rather than in the class: unit propagation is a form of constraint propagation, and on a tree-structured CSP directional arc consistency plays the same role, ensuring that values can be assigned in order without backtracking. Horn tractability comes from the form of the constraints, tree tractability from the structure of the graph.
