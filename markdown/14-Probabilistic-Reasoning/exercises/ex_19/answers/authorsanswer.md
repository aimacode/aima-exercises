**a.** Consider a 3-CNF formula $C_1\land\ldots\land C_n$ with $n$ clauses where each clause is a disjunct $C_i = (\ell_{i1}\lor\ell_{i2}\lor\ell_{i3})$ of literals i.e., each $\ell_{ij}$ is either $P_k$ or $\lnot P_k$ for some atomic proposition $P_1,\ldots,P_m$.

Construct a Bayesian network with a (boolean) variable $S$ for the whole formula, $C_i$ for each clause, and $P_k$ for each atomic proposition. We will define parents and CPTs such that for any assignment to the atomic propositions, $S$ is true if and only if the 3-CNF formula is true.

Atomic propositions have no parents, and are true with probability 0.5. Each clause $C_i$ has as its parents the atomic propositions corresponding to the literals $\ell_{i1}$, $\ell_{i2}$, and $\ell_{i3}$. The clause variable is true iff one of its literals is true. Note that this is a deterministic CPT. Finally, $S$ has all the clause variables $C_i$ as its parents, and is true if and only if all clause variables are true.

Notice that $P(S=True) \gt 0$ if and only if the formula is satisfiable, and exact inference will answer this question.

**b.** Using the same network as in part (a), notice that $P(S=True) = s 2^{-m}$ where $s$ is the number of satisfying assignments to the atomic propositions $P_1,\ldots,P_m$.
