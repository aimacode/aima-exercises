**Clausal form.**

- S1: $A \Leftrightarrow (B \lor E)$ becomes $(\lnot A \lor B \lor E)$, $(\lnot B \lor A)$, $(\lnot E \lor A)$;
- S2: $(\lnot E \lor D)$;
- S3: $(\lnot C \lor \lnot F \lor \lnot B)$;
- S4: $(\lnot E \lor B)$;
- S5: $(\lnot B \lor F)$;
- S6: $(\lnot B \lor C)$.

**DPLL trace.** The trace follows the DPLL of the chapter: at each call it first looks for a pure symbol, then for a unit clause, and otherwise branches on the first unassigned symbol in alphabetical order, $true$ first. Clauses already satisfied are ignored, and false literals are removed from the others.

1. Pure symbol: $D$ occurs only positively (in S2). Set $D = true$; S2 is satisfied. No other symbol is pure and there is no unit clause.
2. Branch on $A = true$. Satisfied: $(\lnot B \lor A)$, $(\lnot E \lor A)$. Remaining: $(B \lor E)$, $(\lnot C \lor \lnot F \lor \lnot B)$, $(\lnot E \lor B)$, $(\lnot B \lor F)$, $(\lnot B \lor C)$. No pure symbol, no unit clause.
   1. Branch on $B = true$. Remaining: $(\lnot C \lor \lnot F)$, $(F)$, $(C)$. No pure symbol; unit clause $F$: set $F = true$, leaving $(\lnot C)$, $(C)$. Unit clause $\lnot C$: set $C = false$, and $(\lnot B \lor C)$ becomes false. Fail.
   2. Branch on $B = false$. Remaining: $(E)$ from $(\lnot A \lor B \lor E)$ and $(\lnot E)$ from $(\lnot E \lor B)$. Unit clause $E$: set $E = true$, and $(\lnot E \lor B)$ becomes false. Fail.

   Both branches fail, so $A = true$ fails.
3. Branch on $A = false$. Satisfied: $(\lnot A \lor B \lor E)$. Remaining: $(\lnot B)$, $(\lnot E)$, $(\lnot C \lor \lnot F \lor \lnot B)$, $(\lnot E \lor B)$, $(\lnot B \lor F)$, $(\lnot B \lor C)$. Pure symbol: $E$ occurs only negatively; set $E = false$. Now $B$ occurs only negatively; set $B = false$. All clauses are satisfied: return $true$.

The model found is $A = B = E = false$, $D = true$, with $C$ and $F$ unassigned (either value works). It is easy to check it against S1 to S6: $A$ and $B \lor E$ are both false, and every implication has a false antecedent or a true consequent. The failure of the $A = true$ branch shows that every model has $A$, $B$ and $E$ false: $A$ would force $B \lor E$, $E$ forces $B$, and $B$ forces $C$ and $F$, contradicting S3.
