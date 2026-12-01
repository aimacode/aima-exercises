An object $x$ is "lost forever from time $t$" if it is lost at $t$ and at every later time, i.e., $\mathit{Lost}(x,t) \land \forall\,t'\ \mathit{Before}(t,t') \Rightarrow \mathit{Lost}(x,t')$, and "eventually" means at some time after $\mathit{Now}$. The assertion is then

$$
\begin{aligned}
&\forall\,x\ \ \mathit{Key}(x) \Rightarrow \exists\,t\ \ \mathit{Before}(\mathit{Now},t) \land \mathit{Lost}(x,t) \land \forall\,t'\ \bigl(\mathit{Before}(t,t') \Rightarrow \mathit{Lost}(x,t')\bigr)\\
\land\ &\forall\,x, y\ \ \mathit{Sock}(x) \land \mathit{Sock}(y) \land \mathit{Pair}(x,y) \Rightarrow \exists\,t\ \ \mathit{Before}(\mathit{Now},t) \land \Bigl[\bigl(\mathit{Lost}(x,t) \land \forall\,t'\ (\mathit{Before}(t,t') \Rightarrow \mathit{Lost}(x,t'))\bigr)\\
&\hspace{14em} \lor \bigl(\mathit{Lost}(y,t) \land \forall\,t'\ (\mathit{Before}(t,t') \Rightarrow \mathit{Lost}(y,t'))\bigr)\Bigr].
\end{aligned}
$$

The disjunction is inside the existential on $t$, which is harmless: if $x$ is lost forever from $t_1$ and $y$ from $t_2$, either time works for the one sock it concerns. The sentence says "at least one" of each pair, so both socks may be lost.
