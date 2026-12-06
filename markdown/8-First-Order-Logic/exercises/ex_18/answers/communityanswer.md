Commutativity of + on the natural numbers:

$$\forall m, n \ \mathit{NatNum}(m) \land \mathit{NatNum}(n) \Rightarrow m + n = n + m .$$

It does **not** follow from the Peano axioms as given in the chapter:

$$\mathit{NatNum}(0), \quad \forall n \ \mathit{NatNum}(n) \Rightarrow \mathit{NatNum}(S(n)), \quad \forall n \ 0 \neq S(n), \quad \forall m, n \ m \neq n \Rightarrow S(m) \neq S(n),$$

$$\forall m \ \mathit{NatNum}(m) \Rightarrow 0 + m = m, \quad \forall m, n \ \mathit{NatNum}(m) \land \mathit{NatNum}(n) \Rightarrow S(m) + n = S(m + n) .$$

Proving commutativity needs induction, which these axioms do not include. The axioms do not say that every $\mathit{NatNum}$ is reached from 0 by applying $S$, so a model may contain extra "numbers" on which + is barely constrained.

**Counter-model.** Let the domain be the ordinary naturals $0, 1, 2, \ldots$ plus extra objects $a_0, a_1, a_2, \ldots$, all satisfying $\mathit{NatNum}$. Let $S(k) = k+1$ and $S(a_k) = a_{k+1}$. Define + by:

- $k + x = S^k(x)$ for a natural $k$ ($S$ applied $k$ times), for any $x$;
- $a_k + x = a_k$ for any $x$.

Check the axioms: 0 is not a successor, and $S$ is injective; $0 + m = S^0(m) = m$; for natural $m$, $S(m) + n = S^{m+1}(n) = S(m + n)$; for $m = a_k$, $S(a_k) + n = a_{k+1} = S(a_k) = S(a_k + n)$. So all the axioms hold. But

$$a_0 + 1 = a_0 \quad \text{while} \quad 1 + a_0 = S(a_0) = a_1 \neq a_0 ,$$

so the commutativity sentence is false in this model.

In the intended model (only the standard naturals) commutativity is true, and adding the first-order induction schema (as in Peano arithmetic) makes it provable, by induction first on $n$ to prove $m + 0 = m$ and $m + S(n) = S(m + n)$, and then on $m$.
