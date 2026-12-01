**a.** $\{x/A,\ y/A,\ z/B\}$, which makes both sentences $P(A, A, B)$.

**b.** No unifier exists. The first arguments give $y/G(x, x)$, and then the second arguments require $G(A, B) = G(x, x)$, i.e., $x/A$ and $x/B$ at the same time, which is impossible since $A$ and $B$ are distinct constants.

**c.** $\{x/Jerry,\ y/Jerry\}$: the second arguments give $y/Jerry$, and then $Father(Jerry) = Father(x)$ gives $x/Jerry$; both sentences become $Older(Father(Jerry), Jerry)$.

**d.** No unifier exists. The first arguments give $x/Father(y)$, and then the second arguments require $y = Father(y)$, which fails the occurs check: no finite term is equal to its own father.
