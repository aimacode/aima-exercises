Take the clauses

$$P(x) \lor Q(x) \qquad\text{and}\qquad \lnot P(A) \lor \lnot P(B).$$

Resolving $P(x)$ with $\lnot P(A)$, unifier $\{x/A\}$, gives $Q(A) \lor \lnot P(B)$; resolving $P(x)$ with $\lnot P(B)$, unifier $\{x/B\}$, gives $Q(B) \lor \lnot P(A)$.

Even in propositional logic it happens when two pairs of complementary literals exist: $P \lor Q$ and $\lnot P \lor \lnot Q$ resolve on $P$ to $Q \lor \lnot Q$ and on $Q$ to $P \lor \lnot P$ (both tautologies, since resolving on two pairs at once is not allowed).
