**a.** The neighbors of [1,1] are [1,2], [2,1] and [2,2]. Exactly two of them contain mines:

$$(X_{1,2} \land X_{2,1} \land \lnot X_{2,2}) \lor (X_{1,2} \land \lnot X_{2,1} \land X_{2,2}) \lor (\lnot X_{1,2} \land X_{2,1} \land X_{2,2}) .$$

In CNF the same assertion is "at least two" and "at most two":

$$(X_{1,2} \lor X_{2,1}) \land (X_{1,2} \lor X_{2,2}) \land (X_{2,1} \lor X_{2,2}) \land (\lnot X_{1,2} \lor \lnot X_{2,1} \lor \lnot X_{2,2}) .$$

**b.** "Exactly $k$ of the $n$ neighbors" is "at least $k$" and "at most $k$":

- at most $k$: among any $k+1$ neighbors, at least one is not a mine; for each subset of $k+1$ neighbors, add the clause of their negated symbols;
- at least $k$: among any $n-k+1$ neighbors, at least one is a mine (otherwise $k$ mines could not fit in the other $k-1$ squares); for each subset of $n-k+1$ neighbors, add the clause of their positive symbols.

This gives $\binom{n}{k+1} + \binom{n}{n-k+1} = \binom{n}{k+1} + \binom{n}{k-1}$ clauses (with $\binom{n}{j} = 0$ for $j \lt 0$ or $j \gt n$). For the 3 neighbors of a corner and $k = 2$ it gives the 4 clauses of part a; for $n = 8$ the worst case is 112 clauses.

**c.** The KB contains, for every probed square, the clause $\lnot X_{i,j}$ (the agent survived) and the CNF of part b for its revealed number. To prove that square $[i,j]$ contains a mine, run DPLL on $KB \land \lnot X_{i,j}$: if it is unsatisfiable, $KB \models X_{i,j}$. To prove that it is safe, run DPLL on $KB \land X_{i,j}$: if it is unsatisfiable, $KB \models \lnot X_{i,j}$. If both are satisfiable, the evidence does not decide the square. Only the probed squares and their unprobed neighbors (the fringe) appear in the KB, so the problems stay small.

**d.** By part b with $n = N$ and $k = M$, the global constraint needs $\binom{N}{M+1} + \binom{N}{M-1}$ clauses, which grows like $N^{M+1}$ for fixed $M$ and is astronomically large for real boards (e.g., $N = 480$, $M = 99$). Instead, DPLL can treat the constraint procedurally by keeping two counters along the current branch, $t$ = symbols assigned $true$ and $u$ = symbols still unassigned:

- fail as soon as $t \gt M$ or $t + u \lt M$;
- when $t = M$, assign $false$ to all unassigned symbols (a generalized unit propagation), and when $t + u = M$, assign them all $true$.

This is a cardinality constraint handled by a special-purpose propagator, as in pseudo-Boolean solvers. (Another option is a polynomial encoding with auxiliary counter variables, $O(NM)$ clauses.)

**e.** No. Adding a sentence to a KB can only remove models, so anything entailed by the local KB is still entailed by the local KB plus the global constraint (monotonicity). The global constraint can only add conclusions, e.g., that all remaining unknown squares are safe once all $M$ mines have been located.

**f.** On an $N \times 1$ board, suppose the probed squares alternate with unprobed ones and every probe shows 1:
```
?  1  ?  1  ?  1  ?  1  ?
```
Each 1 says that exactly one of the two unknown squares beside it is a mine, i.e., consecutive unknowns have opposite contents. So the unknowns alternate mine, safe, mine, ...: learning the contents of the leftmost unknown square determines the contents of the rightmost one, however far away it is. On a 2-D board, chains of probes along a wall or in a corridor between revealed regions produce the same effect.
