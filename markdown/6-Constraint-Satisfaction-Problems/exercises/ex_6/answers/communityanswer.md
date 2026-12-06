**Ternary constraint $A + B = C$.** Introduce an auxiliary variable $X$ whose domain is the set of triples that satisfy the constraint:

$$D_X = \{(a, b, c) : a \in D_A,\ b \in D_B,\ c \in D_C,\ a + b = c\}$$

(finite, since the domains are finite). Replace the ternary constraint by three binary constraints between $X$ and the original variables:

$$\textit{first}(X) = A, \qquad \textit{second}(X) = B, \qquad \textit{third}(X) = C.$$

Any solution of the original constraint $(a, b, c)$ gives a solution of the new ones with $X = (a,b,c)$, and conversely, if the three binary constraints hold, then $(A, B, C) = X$, which is a triple with $A + B = C$. So the two problems have the same solutions on $A$, $B$, $C$.

(The hint's version with pairs works the same way: let $X$ range over pairs $(a, b)$ with $a + b \in D_C$, and use the binary constraints "$A$ is the first element of $X$", "$B$ is the second element of $X$" and "$C$ is the sum of the elements of $X$".)

**Constraints with more variables.** A constraint $R(V_1, \ldots, V_n)$ on $n$ variables is treated the same way: introduce $X$ with domain the set of $n$-tuples of $D_{V_1} \times \cdots \times D_{V_n}$ that satisfy $R$, and the $n$ binary constraints "$V_i$ is the $i$-th element of $X$", $i = 1, \ldots, n$. (This is the *dual*, or hidden-variable, encoding; the domain of $X$ can be large, up to $d^n$ values for domains of size $d$.)

**Unary constraints.** A unary constraint $R(V)$ is eliminated by restricting the domain: $D_V \leftarrow \{v \in D_V : R(v)\}$. This is node consistency, and it leaves the set of solutions unchanged.

Applying these three transformations to every constraint turns any CSP with finite domains into an equivalent CSP whose constraints are all binary.
