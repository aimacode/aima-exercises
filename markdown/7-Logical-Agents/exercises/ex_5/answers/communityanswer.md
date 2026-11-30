Recall that $\alpha \models \beta$ iff every model of $\alpha$ is a model of $\beta$.

1. **Correct.** $False$ has no models, so it entails every sentence.
2. **Incorrect.** Every model satisfies $True$ and none satisfies $False$.
3. **Correct.** The only model of $A \land B$ has $A = B = true$, where $A \Leftrightarrow B$ is true.
4. **Incorrect.** $A = B = false$ satisfies $A \Leftrightarrow B$ but not $A \lor B$.
5. **Correct.** The models of $A \Leftrightarrow B$ are $A = B = true$ and $A = B = false$, and $\lnot A \lor B$ is true in both.
6. **Correct.** $A \lor B$ entails the weaker clause $A \lor B \lor C$, and $B \land C \land D \Rightarrow E$ is the clause $\lnot B \lor \lnot C \lor \lnot D \lor E$, which is entailed by the stronger clause $\lnot C \lor \lnot D \lor E$.
7. **Incorrect.** $A = true$, $C = false$, $D = true$, $E = false$ makes the left-hand side true (the second clause is satisfied by $\lnot C$) and $\lnot D \lor E$ false.
8. **Correct.** $\lnot(A \Rightarrow B) \equiv A \land \lnot B$, so the sentence is satisfied by $A = true$, $B = false$.
9. **Correct.** The right-hand side is $\lnot A \lor C \lor \lnot B \lor C$, i.e., $\lnot A \lor \lnot B \lor C$, which is exactly the CNF of the left-hand side: the two sentences are equivalent.
10. **Correct.** $(A \Rightarrow C) \land (B \Rightarrow C) \equiv (\lnot A \lor C) \land (\lnot B \lor C) \equiv C \lor (\lnot A \land \lnot B)$ by distributivity.
11. **Correct.** $A = B = true$ satisfies both conjuncts.
12. **Correct.** For every assignment to $A$ and $B$ exactly one value of $C$ makes $(A \Leftrightarrow B) \Leftrightarrow C$ true, so it is true in half of all models, i.e., $2^{n-1}$ out of $2^n$ for $n$ symbols. $A \Leftrightarrow B$ is also true in half of the models, so the counts are equal.
