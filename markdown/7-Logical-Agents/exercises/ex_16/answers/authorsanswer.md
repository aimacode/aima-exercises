**a.** $P \Rightarrow Q$ is equivalent to $\lnot P \lor Q$ by implication elimination (Figure 7.11), and $\lnot (P_1 \land \cdots \land P_m)$ is equivalent to $(\lnot P_1 \lor \cdots \lor \lnot P_m)$ by de Morgan's rule, so $(\lnot P_1 \lor \cdots \lor \lnot P_m \lor Q)$ is equivalent to $(P_1 \land \cdots \land P_m) \Rightarrow Q$.

**b.** A clause can have positive and negative literals; let the negative literals have the form $\lnot P_1,\ldots,\lnot P_m$ and let the positive literals have the form $Q_1,\ldots, Q_n$, where the $P_i$s and $Q_j$s are symbols. Then the clause can be written as $(\lnot P_1 \lor \cdots \lor \lnot P_m \lor Q_1 \lor \cdots \lor Q_n)$. By the previous argument, with $Q = Q_1 \lor \cdots \lor Q_n$, it is immediate that the clause is equivalent to

$$(P_1 \land \cdots \land P_m) \Rightarrow Q_1 \lor \cdots \lor Q_n\ .$$

**c.** For atoms $p_i, q_i,r_i, s_i$ where $p_j = q_k$:

$$\begin{array}{lll} {\begin{array}{l} p_1\land \ldots\ p_j\ \ldots \land p_{n_1} \Rightarrow r_1 \lor \ldots r_{n_2} \\ s_1\land \ldots \land s_{n_3} \Rightarrow q_1\lor \ldots\ q_k\ \ldots \lor q_{n_4} \end{array}} \over {p_1\land \ldots p_{j-1} \land p_{j+1} \land \ldots \land p_{n_1} \land s_1 \land \ldots s_{n_3} \Rightarrow r_1 \lor \ldots r_{n_2} \lor q_1 \lor \ldots\ q_{k-1} \lor q_{k+1} \lor \ldots \lor q_{n_4}} \end{array}$$
