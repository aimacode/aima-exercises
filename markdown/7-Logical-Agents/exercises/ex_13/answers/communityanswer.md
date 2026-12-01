A sentence is valid if it is true in all the rows of its truth table, unsatisfiable if it is true in none, and neither otherwise; we give for each sentence the number of rows in which it is true.

**a.** $Smoke \Rightarrow Smoke$ is valid (2 rows out of 2): it is equivalent to $\lnot Smoke \lor Smoke$.

**b.** $Smoke \Rightarrow Fire$ is neither (3 rows out of 4): it is false only when $Smoke$ is true and $Fire$ false.

**c.** $(Smoke \Rightarrow Fire) \Rightarrow (\lnot Smoke \Rightarrow \lnot Fire)$ is neither (3 rows out of 4): it is false when $Smoke$ is false and $Fire$ true, since then the premise is true and the conclusion false. In fact, $\lnot Smoke \Rightarrow \lnot Fire$ is the inverse of the premise, equivalent to its converse $Fire \Rightarrow Smoke$, which does not follow from it.

**d.** $Smoke \lor Fire \lor \lnot Fire$ is valid (4 rows out of 4), since it contains $Fire \lor \lnot Fire$.

**e.** $((Smoke \land Heat) \Rightarrow Fire) \Leftrightarrow ((Smoke \Rightarrow Fire) \lor (Heat \Rightarrow Fire))$ is valid (8 rows out of 8). Eliminating the implications, the left side is $\lnot Smoke \lor \lnot Heat \lor Fire$, and the right side is $\lnot Smoke \lor Fire \lor \lnot Heat \lor Fire$, which is the same clause.

**f.** $Big \lor Dumb \lor (Big \Rightarrow Dumb)$ is valid (4 rows out of 4), since it is equivalent to $Big \lor Dumb \lor \lnot Big \lor Dumb$, which contains $Big \lor \lnot Big$.

**g.** $(Big \land Dumb) \lor \lnot Dumb$ is neither (3 rows out of 4): by distributivity it is equivalent to $Big \lor \lnot Dumb$, which is false only when $Big$ is false and $Dumb$ true.
