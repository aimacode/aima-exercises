A problem $P'$ is a relaxation of $P$ if every solution of $P$ is also a solution of $P'$ (so that the optimal cost of $P'$ is a lower bound on that of $P$). Let $P'$ be $P$ with the negative effects (the delete lists) removed from every action, and let all preconditions and goals be conjunctions of positive literals.

Let $a_1, \ldots, a_k$ be a solution of $P$, with states $s_0, s_1, \ldots, s_k$ in $P$ and $s'_0, s'_1, \ldots, s'_k$ in $P'$, where $s'_0 = s_0$. I show by induction that $s_i \subseteq s'_i$ (as sets of true fluents). It holds for $i = 0$; if $s_{i-1} \subseteq s'_{i-1}$, then

$$
s_i = \bigl(s_{i-1} \setminus \mathit{Del}(a_i)\bigr) \cup \mathit{Add}(a_i) \subseteq s'_{i-1} \cup \mathit{Add}(a_i) = s'_i .
$$

The preconditions of $a_i$ are positive literals true in $s_{i-1}$, hence they belong to $s_{i-1} \subseteq s'_{i-1}$, and $a_i$ is applicable in $P'$ as well; at the end, the positive goal literals are true in $s_k \subseteq s'_k$. Hence $a_1, \ldots, a_k$ is a solution of $P'$, which is therefore a relaxation of $P$.

The assumption on positive literals is needed: a negative precondition or goal $\lnot F$ that holds in $s_i$ may fail in the larger state $s'_i$, if $F$ was deleted in $P$ and is still present in $P'$, and then a solution of $P$ need not be a solution of $P'$.
