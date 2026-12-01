Resolution is a refutation procedure: it is complete for showing that a set of clauses is unsatisfiable, i.e., if the set is unsatisfiable, resolution eventually derives the empty clause.

A sentence $\alpha$ is unsatisfiable if and only if its clausal form is; hence one converts $\alpha$ to conjunctive normal form (with Skolemization, which preserves satisfiability) and applies resolution until the empty clause is derived.

A sentence $\alpha$ is valid if and only if $\lnot\alpha$ is unsatisfiable; hence one converts $\lnot\alpha$ to conjunctive normal form and derives the empty clause from it in the same way. (Showing that $KB \models \alpha$ is the special case in which one refutes $KB \land \lnot\alpha$.)

In first-order logic both procedures are only semidecision procedures: if $\alpha$ is unsatisfiable (respectively valid) the empty clause is found after a finite number of steps, but if it is not, resolution may go on forever, without ever being able to report that $\alpha$ is satisfiable (respectively not valid).
