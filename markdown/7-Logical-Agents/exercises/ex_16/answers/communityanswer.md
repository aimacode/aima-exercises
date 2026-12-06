**1.** By De Morgan's law, $\lnot P_1 \lor \cdots \lor \lnot P_m \equiv \lnot(P_1 \land \cdots \land P_m)$, so the clause is $\lnot(P_1 \land \cdots \land P_m) \lor Q$, and by implication elimination ($\alpha \Rightarrow \beta \equiv \lnot\alpha \lor \beta$) this is $(P_1 \land \cdots \land P_m) \Rightarrow Q$.

**2.** Any clause is a disjunction of negative literals $\lnot P_1, \ldots, \lnot P_m$ and positive literals $Q_1, \ldots, Q_n$. Grouping them and applying the same two steps,

$$\lnot P_1 \lor \cdots \lor \lnot P_m \lor Q_1 \lor \cdots \lor Q_n \equiv \lnot(P_1 \land \cdots \land P_m) \lor (Q_1 \lor \cdots \lor Q_n) \equiv (P_1 \land \cdots \land P_m) \Rightarrow (Q_1 \lor \cdots \lor Q_n) .$$

When $m = 0$ the premise is the empty conjunction $True$, and when $n = 0$ the conclusion is the empty disjunction $False$.

**3.** If the conclusion of one sentence contains a symbol $Q_j$ that appears in the premise of the other as $R_k = Q_j$, then from

$$(P_1 \land \cdots \land P_m) \Rightarrow (Q_1 \lor \cdots \lor Q_n) \quad \text{and} \quad (R_1 \land \cdots \land R_l) \Rightarrow (S_1 \lor \cdots \lor S_p)$$

infer

$$(P_1 \land \cdots \land P_m \land R_1 \land \cdots \land R_{k-1} \land R_{k+1} \land \cdots \land R_l) \Rightarrow (Q_1 \lor \cdots \lor Q_{j-1} \lor Q_{j+1} \lor \cdots \lor Q_n \lor S_1 \lor \cdots \lor S_p) ,$$

removing repeated symbols on either side (factoring). Informally: the premises are conjoined, the conclusions are disjoined, and the resolved symbol is dropped from both. Modus Ponens is the special case $m = 0$, $n = 1$, and resolving $True \Rightarrow Q$ against $Q \Rightarrow False$ gives the empty clause $True \Rightarrow False$.
