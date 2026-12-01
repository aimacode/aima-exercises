**a.** The premise and the conclusion are

$$\forall x\;\; Horse(x) \Rightarrow Animal(x),$$

$$\forall h\;\; (\exists x\;\; Horse(x) \land HeadOf(h, x)) \Rightarrow (\exists y\;\; Animal(y) \land HeadOf(h, y)).$$

**b.** The premise becomes the clause $\lnot Horse(x) \lor Animal(x)$. The negated conclusion is $\exists h\;\; (\exists x\;\; Horse(x) \land HeadOf(h, x)) \land \lnot(\exists y\;\; Animal(y) \land HeadOf(h, y))$; moving the negation inwards gives $\forall y\;\; \lnot Animal(y) \lor \lnot HeadOf(h, y)$, and Skolemizing $h$ and $x$ with the constants $H$ and $X$ (they are not inside any universal quantifier) gives the three clauses

$$Horse(X),\qquad HeadOf(H, X),\qquad \lnot Animal(y) \lor \lnot HeadOf(H, y).$$

**c.** Resolution derives the empty clause in three steps:

1. $HeadOf(H, X)$ with $\lnot Animal(y) \lor \lnot HeadOf(H, y)$, with $\{y/X\}$, gives $\lnot Animal(X)$;
2. $\lnot Animal(X)$ with $\lnot Horse(x) \lor Animal(x)$, with $\{x/X\}$, gives $\lnot Horse(X)$;
3. $\lnot Horse(X)$ with $Horse(X)$ gives the empty clause.

Hence the premise entails the conclusion.
