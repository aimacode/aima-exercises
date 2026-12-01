**a.** Write the parents of $X$ as $\textbf{U} \cup \textbf{V}$ and those of $Y$ as $\textbf{V} \cup \textbf{W} \cup \{X\}$, where $\textbf{V}$ holds the common parents and $\textbf{U}$, $\textbf{W}$ are disjoint, with $u$, $v$, $w$ variables respectively (so $m = u + v$ and $n = v + w + 1$). A CPT for a $k$-valued variable with $p$ parents has $(k-1)k^p$ independent parameters. Before the reversal the two CPTs have

$$(k-1)\,(k^{u+v} + k^{v+w+1})$$

parameters. After it, $Y$ has the parents $\textbf{U} \cup \textbf{V} \cup \textbf{W}$ and $X$ has the parents $\textbf{U} \cup \textbf{V} \cup \textbf{W} \cup \{Y\}$, so the two CPTs have

$$(k-1)\,(k^{u+v+w} + k^{u+v+w+1}).$$

Since $k \ge 2$, one has $k^{u+v+w} \ge k^{u+v}$ (as $w \ge 0$) and $k^{u+v+w+1} \ge k^{v+w+1}$ (as $u \ge 0$); hence the number of parameters cannot decrease, and the other CPTs of the network are unchanged. For instance, with Boolean variables and $u = v = w = 1$, the CPTs of $X$ and $Y$ go from $4 + 8$ to $8 + 16$ parameters (12 more), and the whole network from 15 to 27.

**b.** The total remains constant if and only if both inequalities are equalities, i.e., $w = 0$ and $u = 0$: $X$ and $Y$ have the same parents apart from $X$ itself, which is a parent of $Y$.

**c.** Only the CPTs of $X$ and $Y$ change, and every other factor of the joint distribution is the same in the two networks, so it suffices to show that the product of the new CPTs of $X$ and $Y$ equals the product of the old ones. (The new network is acyclic, under the condition for arc reversal that there is no other directed path from $X$ to $Y$.) By the definition of the new CPTs,

$$\textbf{P}(Y \mid \textbf{U},\textbf{V},\textbf{W})\, \textbf{P}(X \mid \textbf{U},\textbf{V},\textbf{W}, Y) = \textbf{P}(Y \mid \textbf{U},\textbf{V},\textbf{W})\, \frac{\textbf{P}(Y \mid X, \textbf{V}, \textbf{W})\, \textbf{P}(X \mid \textbf{U}, \textbf{V})}{\textbf{P}(Y \mid \textbf{U},\textbf{V},\textbf{W})} = \textbf{P}(Y \mid X, \textbf{V}, \textbf{W})\, \textbf{P}(X \mid \textbf{U}, \textbf{V}),$$

which is the product of the old CPTs. It remains to check that the new CPTs are distributions: $\textbf{P}(Y \mid \textbf{U},\textbf{V},\textbf{W})$ sums to 1 over $y$ because each $\textbf{P}(Y \mid \textbf{V}, \textbf{W}, x)$ does and the weights $P(x \mid \textbf{U}, \textbf{V})$ sum to 1, and $\textbf{P}(X \mid \textbf{U},\textbf{V},\textbf{W}, Y)$ sums to 1 over $x$ because the numerators sum to $\sum_x P(y \mid x, \textbf{V}, \textbf{W}) P(x \mid \textbf{U}, \textbf{V})$, which is the denominator. Hence the two networks define the same joint distribution.
