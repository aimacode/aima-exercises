We use the situation-calculus language of the previous exercises: $\mathit{IsDisplayed}(w,s)$, the edge coordinates $\mathit{Left}$, $\mathit{Right}$, $\mathit{Bottom}$, $\mathit{Top}$ (with $y$ growing upward), $\mathit{InFront}(w_1,w_2,s)$, $\mathit{Overlap}(w_1,w_2,s)$, the actions $\mathit{Create}(w)$ and $\mathit{Minimize}(w)$, and $\mathit{Poss}$ and $\mathit{Result}$.

**a.** $W_1$ is behind $W_2$, the two overlap, and $W_1$ extends beyond $W_2$ above and below:

$$
\begin{aligned}
&\mathit{IsDisplayed}(W_1, S_0) \land \mathit{IsDisplayed}(W_2, S_0) \land \mathit{InFront}(W_2, W_1, S_0) \land \mathit{Overlap}(W_1, W_2, S_0)\\
&\land \mathit{Top}(W_1, S_0) > \mathit{Top}(W_2, S_0) \land \mathit{Bottom}(W_1, S_0) < \mathit{Bottom}(W_2, S_0).
\end{aligned}
$$

**b.** $\forall\,w, s\ \ \mathit{IsDisplayed}(w, s) \Rightarrow \mathit{Top}(w, s) > \mathit{Bottom}(w, s)$.

**c.** $\forall\,w, s\ \ \mathit{Poss}(\mathit{Create}(w), s) \Rightarrow \mathit{IsDisplayed}(w, \mathit{Result}(\mathit{Create}(w), s))$.

**d.** $\forall\,w, s\ \ \mathit{Poss}(\mathit{Minimize}(w), s) \Rightarrow \mathit{IsDisplayed}(w, s)$.

Note that "only if" in (d) gives the converse of the sentence "a window can be minimized if it is displayed"; the possibility axiom of the previous exercise is the biconditional, which states both.
