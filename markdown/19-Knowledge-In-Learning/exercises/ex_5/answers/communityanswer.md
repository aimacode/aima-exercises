In clausal form $C$, $C_1$ and $C_2$ are disjunctions of literals, and a binary resolvent is $C = (C_1 - \{l_1\})\theta \cup (C_2 - \{l_2\})\theta$, where $l_1 \in C_1$ and $l_2 \in C_2$ are complementary once unified by $\theta$. Inverse resolution has to choose the literal resolved upon, the parent each literal of $C$ comes from and the substitution that the unifier undoes.

**a.** Here $C = P(A,B)$ and $C_1 = \lnot P(x,y) \lor Q(x,y)$, and no $C_2$ exists. In fact, whichever literal of $C_1$ is resolved upon, the other one survives (instantiated) in the resolvent: resolving on $Q(x,y)$ leaves the negative literal $\lnot P(x,y)\theta$, while resolving on $\lnot P(x,y)$ leaves $Q(x,y)\theta$; neither of them is the positive literal $P(A,B)$. However, the exercise becomes solvable if the implication is read in the other direction, $C_1 = Q(x,y) \Rightarrow P(x,y)$: then $C_2 = Q(A,B)$ (i.e., ${True} \Rightarrow Q(A,B)$) gives $C = P(A,B)$ with $\theta = \{x/A, y/B\}$.

**b.** With both parents free there are several kinds of solution, which differ in where $P(A,B)$ comes from and in which parent holds the positive literal resolved upon:

- $P(A,B)$ produced by the unifier: $C_1 = Q(x,y) \Rightarrow P(x,y)$, $C_2 = {True} \Rightarrow Q(A,B)$;
- $P(A,B)$ already ground in the parent whose premise is resolved away: $C_1 = Q(z) \Rightarrow P(A,B)$, $C_2 = {True} \Rightarrow Q(w)$;
- $P(A,B)$ in the parent whose conclusion is resolved away: $C_1 = {True} \Rightarrow P(A,B) \lor Q(z)$, $C_2 = Q(w) \Rightarrow {False}$;
- $P(A,B)$ in both parents, merged in the resolvent: $C_1 = Q(z) \Rightarrow P(A,B)$, $C_2 = {True} \Rightarrow P(A,B) \lor Q(w)$.

**c.** Now $C = \lnot P(x,y) \lor P(x,f(y))$ has two literals, which may come from different parents or from the same one, and the function symbol $f$ may be in a parent or be introduced by the unifier:

- one literal from each parent, $f$ in $C_2$: $C_1 = P(x,y) \Rightarrow Q(x,y)$, $C_2 = Q(u,v) \Rightarrow P(u,f(v))$ (an intermediate predicate $Q$ is invented, as in the chapter);
- one literal from each parent, $f$ in $C_1$: $C_1 = P(x,y) \Rightarrow Q(x,f(y))$, $C_2 = Q(u,v) \Rightarrow P(u,v)$, where the unifier $\{v/f(y)\}$ moves $f$ into the conclusion;
- both literals from $C_1$: $C_1 = P(x,y) \land Q(z) \Rightarrow P(x,f(y))$, $C_2 = {True} \Rightarrow Q(w)$ (here $C_1$ is $C$ with one more premise, which $C_2$ discharges).
