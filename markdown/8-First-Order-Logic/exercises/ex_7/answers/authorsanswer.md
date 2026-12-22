Validity in first-order logic requires truth in all possible models:

**a.** $(\exists x\ x= x) \Rightarrow (\forall\,y\; \exists z\ y= z)$.

Valid. The LHS is valid by itself&mdash;in standard FOL, every model has at least one object; hence, the whole sentence is valid iff the RHS is valid. (Otherwise, we can find a model where the LHS is true and the RHS is false.) The RHS is valid because for every value of $y$ in any given model, there is a $z$&mdash;namely, the value of $y$ itself&mdash;that is identical to $y$.

**b.** $\forall\,x\; P(x) \lor \lnot P(x)$.

Valid. For any relation denoted by $P$, every object $x$ is either in the relation or not in it.

**c.** $\forall\,x\; \mathit{Smart}(x) \lor (x= x)$.

Valid. In every model, every object satisfies $x= x$, so the disjunction is satisfied regardless of whether $x$ is smart.
