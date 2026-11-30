**a.** Let the domain be the integers and $P(x,y)$ mean $x < y$. Every integer has a larger one, so $\forall\,x\,\exists\,y\;P(x,y)$ is true, but no integer is smaller than itself, so $\exists\,q\;P(q,q)$ is false.

**b.** The premise in clausal form is $P(x,F(x))$, with $F$ a Skolem function, and the negated goal $\lnot\exists\,q\;P(q,q)$ is the clause $\lnot P(q,q)$. Without the occurs check the unifier of $P(x,F(x))$ and $P(q,q)$ is accepted ($\{q/x\}$ and then $x$ bound to $F(x)$, a cyclic term), so resolution produces the empty clause and the engine claims the goal is proved.

**c.** The premise now becomes $P(x,Sk0)$. Resolving with the negated goal $\lnot P(q,q)$ under the legitimate unifier $\{x/Sk0,\; q/Sk0\}$ gives the empty clause, so again the invalid conclusion $\exists\,q\;P(q,q)$ is "proved".

**d.** From the premises $\exists\,x\;P(x)$ and $\lnot P(A)$ (some object has property $P$, but $A$ does not), which are consistent, Skolemization gives the clauses $P(Sk1)$ and $\lnot P(A)$. Treating $\{Sk1/A\}$ as a unifier resolves them to the empty clause, so the engine would conclude that the premises are contradictory and would then "prove" any sentence whatsoever.
