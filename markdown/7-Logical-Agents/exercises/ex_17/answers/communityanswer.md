The assertion is about radicals only: if $R$, then $C$ implies $E$ and $\lnot C$ implies $\lnot E$, i.e., $R \Rightarrow (E \Leftrightarrow C)$; when $\lnot R$ it says nothing.

**a.**

1. $(R \land E) \Leftrightarrow C$: **incorrect.** It also says that every conservative is a radical and electable. The model $R = false$, $C = true$ falsifies it although the assertion holds there.
2. $R \Rightarrow (E \Leftrightarrow C)$: **correct.**
3. $R \Rightarrow ((C \Rightarrow E) \lor \lnot E)$: **incorrect.** $(C \Rightarrow E) \lor \lnot E \equiv \lnot C \lor E \lor \lnot E \equiv True$, so the sentence is valid and says nothing at all.

**b.** All three can be written in Horn form (every clause with at most one positive literal):

1. $(R \land E) \Leftrightarrow C \equiv (\lnot R \lor \lnot E \lor C) \land (\lnot C \lor R) \land (\lnot C \lor E)$;
2. $R \Rightarrow (E \Leftrightarrow C) \equiv (\lnot R \lor \lnot E \lor C) \land (\lnot R \lor \lnot C \lor E)$, i.e., $R \land E \Rightarrow C$ and $R \land C \Rightarrow E$;
3. the sentence is equivalent to $True$, the empty conjunction of clauses, which is trivially Horn.
