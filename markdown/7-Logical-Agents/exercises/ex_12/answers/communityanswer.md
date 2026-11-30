Write $S$, $F$, $H$, $B$, $D$ for $\mathit{Smoke}$, $\mathit{Fire}$, $\mathit{Heat}$, $\mathit{Big}$, $\mathit{Dumb}$.

1. **Valid.** $S \Rightarrow S \equiv \lnot S \lor S \equiv True$.
2. **Neither.** True for $S = false$, false for $S = true$, $F = false$.
3. **Neither.** It is $(\lnot S \lor F) \Rightarrow (S \lor \lnot F)$, i.e., it claims that the inverse $\lnot S \Rightarrow \lnot F$ follows from $S \Rightarrow F$, which it does not. $S = false$, $F = true$ makes the antecedent true and the consequent ($\lnot S \Rightarrow \lnot F$) false; $S = F = true$ makes it true.
4. **Valid.** It contains $F \lor \lnot F \equiv True$.
5. **Valid.** The left side is $\lnot(S \land H) \lor F \equiv \lnot S \lor \lnot H \lor F$; the right side is $\lnot S \lor F \lor \lnot H \lor F \equiv \lnot S \lor \lnot H \lor F$. The two sides are equivalent, so the biconditional is true in every model.
6. **Valid.** Eliminating implications: $\lnot(\lnot S \lor F) \lor \lnot S \lor \lnot H \lor F \equiv (S \land \lnot F) \lor \lnot S \lor \lnot H \lor F$. Distributing, $(S \land \lnot F) \lor \lnot S \equiv \lnot F \lor \lnot S$, so the sentence contains $\lnot F \lor F \equiv True$.
7. **Valid.** $B \lor D \lor (\lnot B \lor D)$ contains $B \lor \lnot B \equiv True$.

All seven answers agree with the full truth tables (8 rows at most).
