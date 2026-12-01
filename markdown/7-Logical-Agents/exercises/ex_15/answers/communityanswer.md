The clauses of Exercise 7.25 are

1. $\lnot A \lor B \lor E$, 2. $\lnot B \lor A$, 3. $\lnot E \lor A$ (from S1),
4. $\lnot E \lor D$ (S2), 5. $\lnot C \lor \lnot F \lor \lnot B$ (S3), 6. $\lnot E \lor B$ (S4), 7. $\lnot B \lor F$ (S5), 8. $\lnot B \lor C$ (S6).

To prove $\lnot A \land \lnot B$ by resolution we add its negation, which is the clause 9. $A \lor B$, and derive the empty clause:

10. from 7 and 5 (on $F$): $\lnot B \lor \lnot C$;
11. from 10 and 8 (on $C$): $\lnot B$;
12. from 11 and 6 (on $B$): $\lnot E$;
13. from 1 and 11 (on $B$): $\lnot A \lor E$;
14. from 13 and 12 (on $E$): $\lnot A$;
15. from 9 and 14 (on $A$): $B$;
16. from 15 and 11 (on $B$): the empty clause.

Hence the clauses entail $\lnot A \land \lnot B$. The intuition is that $B$ would imply $C$ and $F$ (S5, S6), which together exclude $B$ (S3); hence $\lnot B$, then $\lnot E$ (S4), and $A$, which is equivalent to $B \lor E$, is false.
