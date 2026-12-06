Let $S$ be a sentence over the symbols $X_1, \ldots, X_n$. A model $m$ is described exactly by the conjunction of literals $L^m_1 \land \cdots \land L^m_n$, where $L^m_i$ is $X_i$ if $m$ makes $X_i$ true and $\lnot X_i$ otherwise; this conjunction is true in $m$ and in no other model.

"World $m$ is not the case" is the negation of that conjunction, which by De Morgan's law is the clause

$$C_m = \lnot L^m_1 \lor \cdots \lor \lnot L^m_n ,$$

true in every model except $m$.

Let $F$ be the set of models in which $S$ is false, and consider $\bigwedge_{m \in F} C_m$. A model $m'$ satisfies this conjunction iff it satisfies every $C_m$, iff it differs from every $m \in F$, iff $m' \notin F$, iff $S$ is true in $m'$. So the two sentences have the same models, i.e., $S \equiv \bigwedge_{m \in F} C_m$, and the right-hand side is a conjunction of clauses, i.e., a CNF sentence. If $S$ is valid, $F$ is empty and the CNF is the empty conjunction, which is $True$; if $S$ is unsatisfiable, the CNF contains all $2^n$ clauses and is unsatisfiable too.

The construction may produce up to $2^n$ clauses, so it proves existence, not efficiency.
