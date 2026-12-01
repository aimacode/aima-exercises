In the chapter one concludes that, from the determination "nationality determines language" and the single observation that Fernando is a Brazilian who speaks Portuguese, it follows that all Brazilians speak Portuguese, i.e.,

$$\forall x\; Nationality(x,Brazil) \Rightarrow Language(x,Portuguese)\;.$$

Written in full, the determination $Nationality(x,n) \succ Language(x,l)$ is the sentence

$$\forall x, y, n, l\;\; Nationality(x,n) \land Nationality(y,n) \land Language(x,l) \Rightarrow Language(y,l)\;,$$

whose conjunctive normal form is the single clause

$$\lnot Nationality(x,n) \lor \lnot Nationality(y,n) \lor \lnot Language(x,l) \lor Language(y,l)\;. \qquad (1)$$

Fernando's observation gives the two unit clauses $Nationality(Fernando,Brazil)$ (2) and $Language(Fernando,Portuguese)$ (3). To prove the conclusion by refutation, one adds its negation $\exists x\; Nationality(x,Brazil) \land \lnot Language(x,Portuguese)$; Skolemization (with a new constant $S$, an arbitrary Brazilian) turns it into the clauses $Nationality(S,Brazil)$ (4) and $\lnot Language(S,Portuguese)$ (5). The refutation then takes four binary resolution steps:

1. (5) with (1), unifier $\{y/S,\, l/Portuguese\}$: $\lnot Nationality(x,n) \lor \lnot Nationality(S,n) \lor \lnot Language(x,Portuguese)$;
2. this with (4), unifier $\{n/Brazil\}$: $\lnot Nationality(x,Brazil) \lor \lnot Language(x,Portuguese)$;
3. this with (2), unifier $\{x/Fernando\}$: $\lnot Language(Fernando,Portuguese)$;
4. this with (3): the empty clause.

Hence the determination, the observation and the negated conclusion are unsatisfiable together, and the inference is sound. Note that the same clauses do not entail $Language(S,Spanish)$ (resolution saturates without deriving the empty clause), as one expects: the determination can only transfer to $S$ the language observed for Fernando.
