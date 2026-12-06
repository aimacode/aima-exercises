Standardizing apart once and for all gives each sentence of the KB its own variables, but backward chaining may use the same sentence more than once in a single proof, and the different uses need different bindings of the same variable.

Take the KB

$$P(x) \Rightarrow P(F(x)), \qquad P(A)$$

and the query $P(F(F(A)))$. The query unifies with the head of the rule with $\{x/F(A)\}$, giving the subgoal $P(F(A))$. This subgoal again unifies with the head of the same rule, but now one needs $x = A$, while $x$ is already bound to $F(A)$; unifying $P(F(x))$ with $P(F(A))$ under the current substitution fails, so the proof is not found although the query is entailed. The rule is a sentence in which one part ($P(x)$, the body) unifies with another part ($P(F(x))$, the head), so the chain of inferences inevitably reuses it. The fix is to rename the variables of a sentence each time it is used, which is what standard backward chaining does.
