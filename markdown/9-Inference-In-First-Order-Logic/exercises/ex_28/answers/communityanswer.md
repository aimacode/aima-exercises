**a.** The premise and the conclusion are

$$\forall x\;\; Sheep(x) \Rightarrow Animal(x),$$

$$\forall h\;\; (\exists x\;\; Sheep(x) \land HeadOf(h, x)) \Rightarrow (\exists y\;\; Animal(y) \land HeadOf(h, y)).$$

**b.** The premise becomes the clause $\lnot Sheep(x) \lor Animal(x)$. The negation of the conclusion is $\exists h\;\; (\exists x\;\; Sheep(x) \land HeadOf(h, x)) \land \forall y\;\; (\lnot Animal(y) \lor \lnot HeadOf(h, y))$, and Skolemizing the existential variables $h$ and $x$ with two new constants $H$ and $X$ gives the clauses

$$Sheep(X),\qquad HeadOf(H, X),\qquad \lnot Animal(y) \lor \lnot HeadOf(H, y).$$

**c.** Resolving $HeadOf(H, X)$ with the third clause, with $\{y/X\}$, gives $\lnot Animal(X)$; resolving this with the premise, with $\{x/X\}$, gives $\lnot Sheep(X)$, which resolves with $Sheep(X)$ to the empty clause. Hence the conclusion follows from the premise: whatever $H$ is the head of a sheep $X$, the same $X$ is an animal whose head is $H$.
