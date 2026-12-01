With conditional effects, $\mathit{Flip}$ can be written as

$$
\mathit{Action}(\mathit{Flip},\ \textsc{Precond}: \mathit{true},\ \textsc{Effect}: (\textbf{when}\ L: \lnot L) \land (\textbf{when}\ \lnot L: L)).
$$

Let $b$ be a 1-CNF belief state, i.e., a conjunction of literals, which represents the set of worlds in which all its literals are true. The belief state after $\mathit{Flip}$ is the set of worlds obtained from those of $b$ by changing the value of $L$ and leaving all the other fluents as they are. There are three cases.

- $b$ contains $L$: every world of $b$ has $L$ true, and after the action every one has $L$ false; hence the new belief state is $b$ with $L$ replaced by $\lnot L$.
- $b$ contains $\lnot L$: symmetrically, the new belief state is $b$ with $\lnot L$ replaced by $L$.
- $b$ contains neither: for every world of $b$ the world that differs only in $L$ is also in $b$ (no literal of $b$ mentions $L$), so the set of worlds is closed under flipping $L$, and the new belief state is $b$ itself.

In each case the result is a conjunction of literals, i.e., a 1-CNF formula, and it represents the exact belief state, with no loss of information. This shows that conditional effects need not destroy the 1-CNF form, at least when the effect on a fluent depends only on that fluent, as for $L$ here. When the condition of an effect is a fluent different from the one it changes (e.g., $\textbf{when}\ M: L$ with $M$ unknown), the exact result is a formula such as $M \Rightarrow L$, which 1-CNF cannot represent.
