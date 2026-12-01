We use the situation-calculus language of the previous exercise: $\mathit{IsDisplayed}(w,s)$, the edge coordinates $\mathit{Left}$, $\mathit{Right}$, $\mathit{Bottom}$, $\mathit{Top}$ (with $y$ growing upward), $\mathit{InFront}(w_1,w_2,s)$, $\mathit{Overlap}(w_1,w_2,s)$, the actions $\mathit{Create}(w)$ and $\mathit{Minimize}(w)$, and $\mathit{Poss}$ and $\mathit{Result}$.

**a.** $W_1$ is behind $W_2$, the two overlap, and $W_1$ extends beyond $W_2$ on both sides:

$$
\begin{aligned}
&\mathit{IsDisplayed}(W_1, S_0) \land \mathit{IsDisplayed}(W_2, S_0) \land \mathit{InFront}(W_2, W_1, S_0) \land \mathit{Overlap}(W_1, W_2, S_0)\\
&\land \mathit{Left}(W_1, S_0) < \mathit{Left}(W_2, S_0) \land \mathit{Right}(W_2, S_0) < \mathit{Right}(W_1, S_0).
\end{aligned}
$$

**b.** $\forall\,w, s\ \ \mathit{IsDisplayed}(w, s) \Rightarrow \mathit{Top}(w, s) > \mathit{Bottom}(w, s)$.

**c.** $\forall\,w, s\ \ \mathit{Poss}(\mathit{Create}(w), s) \Rightarrow \mathit{IsDisplayed}(w, \mathit{Result}(\mathit{Create}(w), s))$.

**d.** $\forall\,w, s\ \ \mathit{IsDisplayed}(w, s) \Rightarrow \mathit{Poss}(\mathit{Minimize}(w), s)$.

Sentences (b), (c) and (d) follow from the axioms of the previous exercise, the first by induction on situations (the possibility axiom of $\mathit{Resize}$ requires $b < t$, $\mathit{Move}$ shifts both edges by the same amount, and the default position has $B_0 < T_0$).
