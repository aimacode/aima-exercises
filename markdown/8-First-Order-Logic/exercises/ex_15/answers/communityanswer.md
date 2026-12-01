The first two Peano axioms say that $0$ is a natural number and that the successor of a natural number is a natural number. Replacing them by a biconditional, which also says that these are the only ways of being a natural number, gives

$$
\forall\,n\ \ \mathit{NatNum}(n) \Leftrightarrow \bigl[\, n = 0 \lor \exists\,m\ \ \mathit{NatNum}(m) \land n = S(m) \,\bigr].
$$

The implication from right to left is the conjunction of the two original axioms; the one from left to right excludes every object that is neither $0$ nor the successor of a natural number (e.g., $\mathit{John}$, if he is not the successor of anything).

Note, however, that no first-order sentence can exclude *all* the unwanted objects. The axiom is satisfied by a model in which, besides $0, S(0), S(S(0)), \ldots$, there is a chain $\ldots, a_{-1}, a_0, a_1, \ldots$ with $S(a_i) = a_{i+1}$ and $\mathit{NatNum}$ true of all of them, since each $a_i$ is the successor of the natural number $a_{i-1}$. Ruling out such chains requires the induction axiom in its second-order form (and even the first-order induction schema admits nonstandard models, by the compactness theorem). The remaining Peano axioms ($0$ is not a successor, and $S$ is injective) do not help either, since they also allow a cycle $a_1, \ldots, a_k$ with $S(a_i) = a_{i+1}$ and $S(a_k) = a_1$, for which the biconditional reduces to $\mathit{NatNum}(a_1) \Leftrightarrow \cdots \Leftrightarrow \mathit{NatNum}(a_k)$ and is satisfied with $\mathit{NatNum}$ true of all of them, so that the axiom excludes only the objects that are neither $0$ nor the successor of a natural number.
