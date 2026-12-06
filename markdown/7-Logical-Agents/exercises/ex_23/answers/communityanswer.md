Write $F$, $D$, $P$ for $\mathit{Food}$, $\mathit{Drinks}$, $\mathit{Party}$, $L$ for the left-hand side $(F \Rightarrow P) \lor (D \Rightarrow P)$ and $R$ for the right-hand side $(F \land D) \Rightarrow P$.

**a.** Enumerating the 8 models:

| $F$ | $D$ | $P$ | $F \Rightarrow P$ | $D \Rightarrow P$ | $L$ | $R$ | $L \Rightarrow R$ |
|---|---|---|---|---|---|---|---|
| F | F | F | T | T | T | T | T |
| F | F | T | T | T | T | T | T |
| F | T | F | T | F | T | T | T |
| F | T | T | T | T | T | T | T |
| T | F | F | F | T | T | T | T |
| T | F | T | T | T | T | T | T |
| T | T | F | F | F | F | F | T |
| T | T | T | T | T | T | T | T |

The sentence is true in every model, so it is **valid**.

**b.**

$$L = (F \Rightarrow P) \lor (D \Rightarrow P) \equiv (\lnot F \lor P) \lor (\lnot D \lor P) \equiv \lnot F \lor \lnot D \lor P$$

$$R = (F \land D) \Rightarrow P \equiv \lnot(F \land D) \lor P \equiv \lnot F \lor \lnot D \lor P$$

Both sides have the same CNF, the single clause $\lnot F \lor \lnot D \lor P$, so they are equivalent and the sentence has the form $\alpha \Rightarrow \alpha$, which is valid; this matches the table, where the columns $L$ and $R$ coincide.

**c.** To prove validity by resolution, show that the negation is unsatisfiable. $\lnot(L \Rightarrow R) \equiv L \land \lnot R$, whose CNF is the clauses

$$\lnot F \lor \lnot D \lor P, \quad F, \quad D, \quad \lnot P .$$

Resolving $\lnot F \lor \lnot D \lor P$ with $F$ gives $\lnot D \lor P$; with $D$ this gives $P$; with $\lnot P$ this gives the empty clause. So the negation is unsatisfiable and the sentence is valid.
