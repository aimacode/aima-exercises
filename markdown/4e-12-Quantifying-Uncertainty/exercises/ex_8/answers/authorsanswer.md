**a.** False, $\mathbf{P}(A,B) = \mathbf{P}(A)\mathbf{P}(B)$ iff $A \perp\!\!\!\perp B$.

**b.** False, $\mathbf{P}(A\,|\, B) = \frac{\mathbf{P}(A,B)}{\mathbf{P}(B)}$.

**c.** False; e.g., if $A \perp\!\!\!\perp B$ then $\mathbf{P}(A,B) \neq \mathbf{P}(A)\mathbf{P}(B) - \mathbf{P}(A\,|\, B) = \mathbf{P}(A)\mathbf{P}(B) - \mathbf{P}(A)$.

**d.** True by application of the chain rule.

**e.** False, $\mathbf{P}(A,B,C) = \mathbf{P}(C\,|\, A,B)\mathbf{P}(A \,|\, B)\mathbf{P}(B)$.

**f.** False, $\mathbf{P}(A,B,C) = \mathbf{P}(A \,|\, B, C)\mathbf{P}(B \,|\, C)\mathbf{P}(C)$.

**g.** False, $\mathbf{P}(A \,|\, B,C)\mathbf{P}(B \,|\, A,C)\mathbf{P}(C \,|\, A,B) = \frac{\mathbf{P}(A, B, C)^3}{\mathbf{P}(A,B)\mathbf{P}(A,C)\mathbf{P}(B,C)}$.

**h.** True by application of the product rule where $A' = B,C$ and $B' = A$.

**i.** True by application of the product rule where $A' = C$ and $B' = A, B$.

**j.** True by definition of a probability distribution, $\mathbf{P}(C)$, over all assignments&mdash;the marginalization of a conditioned variable.

**k.** True, $X \perp\!\!\!\perp Y \,|\, Z$ by the definition of conditional independence.

**l.** True. Summing out $X$ gives $\mathbf{P}(Y,Z) = \mathbf{P}(Y)\mathbf{P}(Z)$, so $\mathbf{P}(Y \,|\, Z) = \mathbf{P}(Y)$ and $\mathbf{P}(X,Y \,|\, Z) = \mathbf{P}(X,Z)\mathbf{P}(Y)/\mathbf{P}(Z) = \mathbf{P}(X \,|\, Z)\mathbf{P}(Y \,|\, Z)$.

**m.** True. All three variables are mutually independent, so $\mathbf{P}(X,Y \,|\, Z) = \mathbf{P}(X)\mathbf{P}(Y) = \mathbf{P}(X \,|\, Z)\mathbf{P}(Y \,|\, Z)$.
