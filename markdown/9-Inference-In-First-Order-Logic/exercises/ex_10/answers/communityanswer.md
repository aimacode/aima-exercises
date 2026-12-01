Use the two constants $T$ and $F$ and the following 9 ground facts, which describe negation and the truth table of a disjunction of three literals:

$$
\mathit{Not}(T,F), \quad \mathit{Not}(F,T), \quad \mathit{Or}(a,b,c)\ \text{ for each } (a,b,c) \in \lbrace T,F\rbrace^{3} \setminus \lbrace (F,F,F) \rbrace .
$$

Given a 3-SAT problem with propositional symbols $X_1, \ldots, X_n$ and clauses $C_1, \ldots, C_m$, introduce two logical variables $x_i$ and $\bar x_i$ for each symbol, standing for the truth values of $X_i$ and of $\lnot X_i$, and write the definite clause

$$
\mathit{Not}(x_1, \bar x_1) \land \cdots \land \mathit{Not}(x_n, \bar x_n) \land \mathit{Or}(l_{1,1}, l_{1,2}, l_{1,3}) \land \cdots \land \mathit{Or}(l_{m,1}, l_{m,2}, l_{m,3}) \Rightarrow \mathit{Satisfiable},
$$

where $l_{j,k}$ is $x_i$ if the $k$-th literal of $C_j$ is $X_i$ and $\bar x_i$ if it is $\lnot X_i$. The query $\mathit{Satisfiable}$ is entailed by the clause and the 9 facts if and only if some substitution of $T$ and $F$ for the variables makes every conjunct of the body one of the facts, i.e., if and only if there is an assignment in which each $\bar x_i$ is the negation of $x_i$ and each clause has at least one true literal. Such an assignment is a satisfying assignment of the 3-SAT problem, and the substitution found by backward chaining is that assignment. The construction shows that inference with definite clauses is NP-hard even with a single rule and a fixed set of facts, the difficulty being in the length of the body of the rule. This is why the complexity of forward chaining is polynomial only for a bounded number of conjuncts per rule (section 9.3.3).
