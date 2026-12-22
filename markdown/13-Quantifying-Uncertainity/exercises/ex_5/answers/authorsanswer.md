**a.** Each atomic event is a conjunction of $n$ literals, one per variable, with each literal either positive or negative. For the events to be distinct, at least one pair of corresponding literals must be nonidentical; hence, the conjunction of the two events contains the literals $X_i$ and $\lnot X_i$ for some $i$, so the conjunction reduces to $\mathit{False}$.

**b.** Proof by induction on $n$. For $n= 0$, the only event is the empty conjunction $\mathit{True}$, and the disjunction containing only this event is also $\mathit{True}$. Inductive step: assume the claim holds for $n$ variables. The disjunction for $n+1$ variables consists of pairs of disjuncts of the form $(T_n \land X_{n+1}) \lor (T_n \land \lnot X_{n+1})$ for all possible atomic event conjunctions $T_n$. Each pair logically reduces to $T_n$, so the entire disjunction reduces to the disjunction for $n$ variables, which by hypothesis is equivalent to $\mathit{True}$.

**c.** Let $\alpha$ be the sentence in question and $\mu_1,\ldots,\mu_k$ be the atomic event sentences that entail its truth. Let $M_i$ be the model corresponding to $\mu_i$ (its *only* model). To prove that $\mu_1 \lor \ldots \lor \mu_k \equiv \alpha$, simply observe the following:

- Because $\mu_i \models \alpha$, $\alpha$ is true in all the models of $\mu_i$, so $\alpha$ is true in $M_i$.
- The models of $\mu_1 \lor \ldots \lor \mu_k$ are exactly $M_1,\ldots,M_k$ because any two atomic events are mutually exclusive, so any given model can satisfy at most one disjunct, and a model that satisfies a disjunct must be the model corresponding to that atomic event.
- If any model $M$ satisfies $\alpha$, then the corresponding atomic-event sentence $\mu$ entails $\alpha$, so the models of $\alpha$ are exactly $M_1,\ldots,M_k$.

Hence, $\alpha$ and $\mu_1 \lor \ldots \lor \mu_k$ have the same models, so are logically equivalent.
