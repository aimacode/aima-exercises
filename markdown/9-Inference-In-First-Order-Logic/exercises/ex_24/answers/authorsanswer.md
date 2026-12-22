**a.** $\exists\,p\; \forall\,q\; S(p,q) \Leftrightarrow \lnot S(q,q)$.

**b.** There are two clauses, corresponding to the two directions of the implication.

C1: $\lnot S(Sk1,q) \lor \lnot S(q,q)$.

C2: $S(Sk1,q) \lor S(q,q)$.

**c.** Applying factoring to C1, using the substitution $q/Sk1$ gives:

C3: $\lnot S(Sk1,Sk1)$.

Applying factoring to C2, using the substitution $q/Sk1$ gives:

C4: $S(Sk1,Sk1)$.

Resolving C3 with C4 gives the null clause.
