**a.** (A) says that for every natural number $x$ there is a natural number $y$ such that $x \geq y$, i.e., "every number is greater than or equal to some number". (B) says that there is a natural number $y$ such that every $x$ is greater than or equal to it, i.e., "there is a number that is smaller than or equal to every number" (a least number).

**b.** Yes: for each $x$ one can take $y = x$ (or $y = 0$).

**c.** Yes: $y = 0$ is smaller than or equal to every natural number.

**d.** No. Entailment requires (B) to be true in every model of (A), and there are models of (A) in which (B) is false: e.g., the integers with the usual $\geq$, where (A) holds (with $y = x$) and there is no least integer.

**e.** Yes. If some $y_0$ satisfies $x \geq y_0$ for every $x$, then for every $x$ the same $y_0$ is a witness of $\exists y\;\; x \geq y$; in general $\exists y\, \forall x\, \phi$ entails $\forall x\, \exists y\, \phi$.

**f.** Skolemizing (B) with a constant $Y$ gives the clause $x \geq Y$. The negation of (A) is $\exists x\, \forall y\, \lnot(x \geq y)$, which, Skolemizing $x$ with a constant $X$, gives the clause $\lnot(X \geq y)$. These two clauses resolve with the unifier $\{x/X, y/Y\}$ to the empty clause, which proves that (B) entails (A).

**g.** Skolemizing (A), where $y$ depends on $x$, gives the clause $x \geq F(x)$. The negation of (B) is $\forall y\, \exists x\, \lnot(x \geq y)$, and Skolemizing $x$, which depends on $y$, gives $\lnot(G(y) \geq y)$. The only possible resolution step is between these two clauses, and it needs a unifier of $x \geq F(x)$ and $G(y) \geq y$: the first arguments give $x/G(y)$, and then the second arguments require $F(G(y)) = y$, which fails the occurs check, since $y$ occurs in $F(G(y))$. No other clause can be produced, so the proof breaks down at this point. This is as it should be, since (A) does not entail (B): the failed unification reflects the fact that the witness $F(x)$ of (A) depends on $x$, while (B) asks for a single witness for all the $x$.
