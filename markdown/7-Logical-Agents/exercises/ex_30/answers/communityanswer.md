The KB of the figure is $P \Rightarrow Q$, $L \land M \Rightarrow P$, $B \land L \Rightarrow M$, $A \land P \Rightarrow L$, $A \land B \Rightarrow L$, $A$, $B$. DPLL proves $Q$ by refutation, so it runs on the clauses of $KB \land \lnot Q$:

$$(\lnot P \lor Q),\ (\lnot L \lor \lnot M \lor P),\ (\lnot B \lor \lnot L \lor M),\ (\lnot A \lor \lnot P \lor L),\ (\lnot A \lor \lnot B \lor L),\ (A),\ (B),\ (\lnot Q) .$$

**DPLL trace** (pure symbols first, then unit clauses, then branching):

1. No pure symbol (each of $A, B, L, M, P, Q$ appears with both signs). Unit clause $A$: set $A = true$; $(\lnot A \lor \lnot P \lor L)$ becomes $(\lnot P \lor L)$ and $(\lnot A \lor \lnot B \lor L)$ becomes $(\lnot B \lor L)$.
2. Unit clause $B$: set $B = true$; $(\lnot B \lor L)$ becomes $(L)$ and $(\lnot B \lor \lnot L \lor M)$ becomes $(\lnot L \lor M)$.
3. Unit clause $L$: set $L = true$; $(\lnot P \lor L)$ is satisfied, $(\lnot L \lor M)$ becomes $(M)$, $(\lnot L \lor \lnot M \lor P)$ becomes $(\lnot M \lor P)$.
4. Unit clause $M$: set $M = true$; $(\lnot M \lor P)$ becomes $(P)$.
5. Unit clause $P$: set $P = true$; $(\lnot P \lor Q)$ becomes $(Q)$.
6. Unit clause $Q$: set $Q = true$; the clause $(\lnot Q)$ is now false. DPLL returns $false$.

No branching is needed: $KB \land \lnot Q$ is unsatisfiable, so $KB \models Q$. (Taking the unit clause $\lnot Q$ first instead would set $Q = false$ and $P = false$ early, and the contradiction would appear at $(\lnot L \lor \lnot M \lor P)$ after $L$ and $M$; again without branching.)

**Forward chaining** starts from the agenda $A, B$. Popping $A$ decrements the counts of $A \land P \Rightarrow L$ and $A \land B \Rightarrow L$; popping $B$ brings $A \land B \Rightarrow L$ to zero and adds $L$; popping $L$ fires $B \land L \Rightarrow M$ and adds $M$; popping $M$ fires $L \land M \Rightarrow P$ and adds $P$; popping $P$ fires $P \Rightarrow Q$ and $Q$ is proved.

**Comparison.** On a Horn KB, unit propagation is forward chaining: DPLL infers the same symbols, $A, B, L, M, P, Q$, in the same order, and never needs to branch. The differences are in the bookkeeping:

- DPLL works by refutation (it adds $\lnot Q$ and looks for a contradiction), while forward chaining derives $Q$ directly;
- forward chaining keeps a count of unsatisfied premises per clause and is linear in the size of the KB, while a straightforward DPLL rescans the clauses for pure symbols and unit clauses at every call, which is quadratic (watched literals bring it back close to linear);
- forward chaining is complete only for definite clauses, while DPLL would go on to branch if the KB were not Horn.
