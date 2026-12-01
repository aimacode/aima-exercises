**a.** Variable elimination computes

$$\textbf{P}(B \mid j, m) = \alpha\, \textbf{f}_1(B) \times \sum_e \textbf{f}_2(E) \times \sum_a \textbf{f}_3(A, B, E) \times \textbf{f}_4(A) \times \textbf{f}_5(A),$$

where $\textbf{f}_4(A) = \textbf{P}(j \mid A) = \langle 0.90, 0.05 \rangle$ and $\textbf{f}_5(A) = \textbf{P}(m \mid A) = \langle 0.70, 0.01 \rangle$. Summing out $A$ gives $\textbf{f}_6(B, E) = \sum_a \textbf{f}_3(a, B, E) \times 0.9 \cdot 0.7$ or $0.05 \cdot 0.01$, i.e.,

$$f_6(b, e) = 0.95 \cdot 0.63 + 0.05 \cdot 0.0005 = 0.598525,\quad f_6(b, \lnot e) = 0.94 \cdot 0.63 + 0.06 \cdot 0.0005 = 0.59223,$$

$$f_6(\lnot b, e) = 0.29 \cdot 0.63 + 0.71 \cdot 0.0005 = 0.183055,\quad f_6(\lnot b, \lnot e) = 0.001 \cdot 0.63 + 0.999 \cdot 0.0005 = 0.0011295.$$

Summing out $E$ (with $P(e) = 0.002$) gives $\textbf{f}_7(B) = \langle 0.002 \cdot 0.598525 + 0.998 \cdot 0.59223,\ 0.002 \cdot 0.183055 + 0.998 \cdot 0.0011295 \rangle = \langle 0.592243, 0.001493 \rangle$, and multiplying by $\textbf{f}_1(B) = \langle 0.001, 0.999 \rangle$ and normalizing,

$$\textbf{P}(B \mid j, m) = \alpha \langle 0.000592, 0.001492 \rangle \approx \langle 0.284, 0.716 \rangle,$$

which is the answer of the book (and of enumeration).

**b.** Counting the lookups of CPT entries, which dominate the cost, `enumeration_ask` of aima-python makes 30 of them on this query and `elimination_ask` 16. The saving comes from computing the factor of $A$ once, while enumeration recomputes $P(j \mid a) P(m \mid a)$ for each value of $B$ and $E$; on such a small network the difference is a factor of about 2, and it can grow exponentially with the size of the network (e.g., on the chain of (c)).

**c.** For a chain $X_1 \to \cdots \to X_n$ and the query $\textbf{P}(X_1 \mid X_n = true)$, enumeration sums over all the $2^{n-2}$ values of $X_2, \ldots, X_{n-1}$, so it takes time $O(2^n)$; variable elimination sums out $X_{n-1}, X_{n-2}, \ldots, X_2$ one at a time, each step producing a factor over one variable from a factor of two, so it takes time $O(n)$. With the CPT lookups as the measure, enumeration makes $3 \cdot 2^{n-1} - 2$ of them (22, 46, 94, 190, 382, 766 for $n = 4, \ldots, 9$), which doubles at each step, while elimination makes $4n - 4$ (12, 16, ..., 32), which grows by 4.

**d.** In a polytree there is at most one undirected path between two nodes. Consider an elimination order consistent with the network structure, i.e., from the leaves up (in reverse topological order, or towards the query node). Each variable is then summed out when the only factors that mention it are its own CPT and the factors coming from its subtrees, and since no two subtrees share variables, the factor produced mentions only the parents of the variable (possibly with the query), so that it is no larger than its CPT. Each CPT is therefore multiplied and summed out once, with a factor no larger than the CPT itself, and the total work is proportional to the sum of the sizes of the CPTs, i.e., linear in the size of the network.
