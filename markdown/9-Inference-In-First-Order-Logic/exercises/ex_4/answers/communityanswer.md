1. $\{x/A,\; y/B,\; z/B\}$.
2. No unifier. The second arguments give $y = G(A,B)$ and the first ones $y = G(x,x)$, so $G(x,x) = G(A,B)$, which needs $x = A$ and $x = B$.
3. $\{x/John,\; y/John\}$: $Father(y) = Father(x)$ gives $y = x$, and the second arguments give $y = John$.
4. No unifier: $x = Father(y)$ and $x = y$ give $y = Father(y)$, which fails the occurs check.
