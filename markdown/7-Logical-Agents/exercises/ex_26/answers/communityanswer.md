**Clausal form.** Eliminating the implications and the biconditional gives the clauses

1. $\lnot C \lor A$, 2. $\lnot E \lor A$, 3. $C \lor E \lor \lnot A$ (from S1),
4. $D \lor \lnot E$ (S2), 5. $\lnot C \lor \lnot B \lor \lnot F$ (S3), 6. $C \lor \lnot E$ (S4), 7. $F \lor \lnot C$ (S5), 8. $B \lor \lnot C$ (S6).

**DPLL trace.** We follow the DPLL of the chapter: at each call it looks for a pure symbol, then for a unit clause (scanning the clauses in the order above), and otherwise it branches on the first unassigned symbol in alphabetical order, trying $true$ first.

1. $D$ occurs only positively (in 4): set $D = true$. No other symbol is pure, there is no unit clause, and DPLL branches on $A = true$, which satisfies 1 and 2 and reduces 3 to $C \lor E$. No pure symbol and no unit clause: branch on $B = true$, which satisfies 8.
   1. Branch on $C = true$: clauses 5 and 7 become the unit clauses $\lnot F$ and $F$. The first gives $F = false$, which falsifies 7: fail.
   2. Branch on $C = false$: clauses 3 and 6 become the unit clauses $E$ and $\lnot E$. The first gives $E = true$, which falsifies 6: fail.
2. Back to $A = true$, branch on $B = false$, which satisfies 5 and turns 8 into $\lnot C$. Now $F$ occurs only positively (in 7): set $F = true$. Unit clause 8: $C = false$, which turns 3 and 6 into $E$ and $\lnot E$; unit clause 3 gives $E = true$, which falsifies 6: fail. Hence $A = true$ fails.
3. Branch on $A = false$: clause 3 is satisfied, and clauses 1 and 2 become $\lnot C$ and $\lnot E$. $B$ is not pure ($\lnot B$ in 5, $B$ in 8); $E$ is pure (it occurs only in 2, 4 and 6, all negatively): set $E = false$. Then $C$ occurs only negatively (in 1, 5, 7 and 8): set $C = false$. All the clauses are satisfied: return the model.

The model found is $A = false$, $C = false$, $D = true$, $E = false$, with $B$ and $F$ unassigned (any value works). In fact, every model has $A$, $C$ and $E$ false: $C$ would imply $B$ and $F$, which together exclude $C$ (S3), then S4 excludes $E$ and S1 excludes $A$.
