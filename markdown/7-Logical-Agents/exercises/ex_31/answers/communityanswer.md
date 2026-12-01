In propositional form, with the actions applied to a given door at time $t$, the fluent is made true by *Lock*, made false by *Unlock*, and is otherwise unchanged:

$$
\mathit{Locked}^{t+1} \Leftrightarrow \mathit{Lock}^{t} \lor \bigl(\mathit{Locked}^{t} \land \lnot \mathit{Unlock}^{t}\bigr).
$$

For many doors one writes it in first-order form, with the door as an argument of the fluent and of the actions:

$$
\forall\, d, t\ \ \mathit{Door}(d) \Rightarrow \Bigl(\mathit{Locked}(d, t+1) \Leftrightarrow \mathit{Lock}(d,t) \lor \bigl(\mathit{Locked}(d,t) \land \lnot\mathit{Unlock}(d,t)\bigr)\Bigr).
$$

The axiom assumes that *Lock* and *Unlock* are not done on the same door at the same time (otherwise it states that *Lock* wins), which is guaranteed by the action exclusion axioms. It does not need preconditions (locking an already locked door leaves it locked, which the axiom gives as well), but if *Lock* requires, e.g., that the door be closed and that the agent have the key, those conditions belong to the precondition axioms of the action.
