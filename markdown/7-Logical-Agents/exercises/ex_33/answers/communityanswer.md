**a.** The agent is in $S$ at time $t+1$ if and only if it was in $S$ and did nothing, or it was in $\lnot S$ and flipped:

$$S^{t+1} \Leftrightarrow (S^t \land a^t) \lor (\lnot S^t \land b^t).$$

**b.** Eliminating $\Leftrightarrow$ and $\Rightarrow$, moving $\lnot$ inwards and distributing $\lor$ over $\land$ gives the clauses

$$(\lnot S^t \lor \lnot a^t \lor S^{t+1}) \land (S^t \lor \lnot b^t \lor S^{t+1}) \land (\lnot S^{t+1} \lor S^t \lor b^t) \land (\lnot S^{t+1} \lor \lnot S^t \lor a^t) \land (\lnot S^{t+1} \lor a^t \lor b^t)$$

(the right-to-left direction gives the first two, the left-to-right one the other three, plus the valid clause $\lnot S^{t+1} \lor S^t \lor \lnot S^t$, which is dropped). The fact that the agent does exactly one action at each time adds the clauses $a^t \lor b^t$ and $\lnot a^t \lor \lnot b^t$.

**c.** The knowledge base contains the clauses of (b), $\lnot S^t$ and $a^t$, and we add the negation of the goal $\lnot S^{t+1}$, i.e., $S^{t+1}$. Then:

1. $S^{t+1}$ and $\lnot S^{t+1} \lor S^t \lor b^t$ resolve (on $S^{t+1}$) to $S^t \lor b^t$;
2. $S^t \lor b^t$ and $\lnot S^t$ resolve to $b^t$;
3. $b^t$ and $\lnot a^t \lor \lnot b^t$ resolve to $\lnot a^t$;
4. $\lnot a^t$ and $a^t$ resolve to the empty clause.

Hence the knowledge base entails $\lnot S^{t+1}$. Note that the axiom alone is not enough: step 3 uses the fact that the agent cannot do $a$ and $b$ at the same time, without which doing $a$ would not exclude doing $b$ as well.
