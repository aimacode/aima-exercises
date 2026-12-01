Each equivalence $\alpha \equiv \beta$ holds if and only if $\alpha \Leftrightarrow \beta$ is valid, i.e., true in every row of the truth table over the symbols that occur in it; the 12 equivalences of the table have at most 3 symbols, hence at most 8 rows each. For instance, for the distributivity of $\land$ over $\lor$:

| $\alpha$ | $\beta$ | $\gamma$ | $\beta \lor \gamma$ | $\alpha \land (\beta \lor \gamma)$ | $\alpha \land \beta$ | $\alpha \land \gamma$ | $(\alpha \land \beta) \lor (\alpha \land \gamma)$ |
|---|---|---|---|---|---|---|---|
| T | T | T | T | T | T | T | T |
| T | T | F | T | T | T | F | T |
| T | F | T | T | T | F | T | T |
| T | F | F | F | F | F | F | F |
| F | T | T | T | F | F | F | F |
| F | T | F | T | F | F | F | F |
| F | F | T | T | F | F | F | F |
| F | F | F | F | F | F | F | F |

The fifth and the last columns agree in every row, and therefore the two sentences are equivalent. The other equivalences are checked in the same way: commutativity and associativity of $\land$ and $\lor$, double negation, contraposition ($\alpha \Rightarrow \beta \equiv \lnot\beta \Rightarrow \lnot\alpha$, both false only when $\alpha$ is true and $\beta$ false), implication elimination ($\alpha \Rightarrow \beta \equiv \lnot\alpha \lor \beta$, for the same reason), biconditional elimination, the two De Morgan laws and the distributivity of $\lor$ over $\land$. The check is easily automated: `tt_true('(%s) <=> (%s)' % (a, b))` of aima-python returns true for all the 12 pairs, with the symbols $A$, $B$, $C$ in place of $\alpha$, $\beta$, $\gamma$, which is enough, since each equivalence is a schema whose truth table depends only on the truth values of the three sentences.
