**a.**

$$\exists\,p\;\forall\,q\;\; S(p,q) \Leftrightarrow \lnot S(q,q)$$

**b.** Skolemizing $p$ with a constant $P$ and splitting the biconditional:

$$S(P,q) \lor S(q,q) \qquad\qquad \lnot S(P,q) \lor \lnot S(q,q)$$

**c.**
1. Instantiate the first clause with $\{q/P\}$: $S(P,P) \lor S(P,P)$, which factors to $S(P,P)$.
2. Instantiate the second clause with $\{q/P\}$: $\lnot S(P,P) \lor \lnot S(P,P)$, which factors to $\lnot S(P,P)$.
3. Resolving $S(P,P)$ with $\lnot S(P,P)$ gives the empty clause.

So the clauses are unsatisfiable by themselves: the barber $P$ would have to shave himself iff he does not. Note that factoring is needed: binary resolution of the two clauses without it only yields tautologies such as $S(P,P) \lor \lnot S(P,P)$.
