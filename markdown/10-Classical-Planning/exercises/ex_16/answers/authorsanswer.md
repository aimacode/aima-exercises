**a.** We can illustrate the basic idea using the axiom given. Suppose that $\mathit{Shoot}^t$ is true but $\mathit{HaveArrow}^t$ is false. Then the RHS of the axiom is false, so $\mathit{HaveArrow}^{t+1}$ is false, as we would hope. More generally, if an action precondition is violated, then both $\mathit{ActionCausesF}^{t}$ and $\mathit{ActionCausesNotF}^{t}$ are false, so the generic successor-state axiom reduces to

$$F^{t+1} \Leftrightarrow \mathit{False} \lor (F^{t} \land \mathit{True}) \ .$$

which is the same as saying $F^{t+1} \Leftrightarrow F^t$, i.e., nothing happens.

**b.** Yes, the plan plus the axioms will entail goal satisfaction; the axioms will copy every fluent across an illegal action and the rest of the plan will still work. Note that goal entailment is trivially achieved if we add precondition axioms, because then the plan is logically inconsistent with the axioms and every sentence is entailed by a contradiction. Precondition axioms are a way to *prevent* illegal actions in satisfiability-based planning methods.

**c.** No. As written in the situation calculus, the successor-state axioms preclude proving anything about the outcome of a plan with illegal actions. When $\mathit{Poss}(a,s)$ is false, the axioms say nothing about the situation resulting from the action.
