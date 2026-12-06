In the figure $n_1$ is a MIN node, $n_2$ a MAX node, and so on alternately down to the MAX node $n_j$ (so $j$ is even and $n_{j-1}$ is a MIN node). The siblings of $n_i$, children of $n_{i-1}$, are $n_{i1}, \ldots, n_{ib_i}$.

**a.** Each node on the path is the min or the max of its children:

$$n_1 = \min(n_2, n_{21}, \ldots, n_{2b_2}), \qquad n_2 = \max(n_3, n_{31}, \ldots, n_{3b_3}), \qquad \ldots, \qquad n_{j-1} = \min(n_j, n_{j1}, \ldots, n_{jb_j}).$$

Substituting each into the previous one:

$$n_1 = \min\Big(n_{21},\ldots,n_{2b_2},\ \max\big(n_{31},\ldots,n_{3b_3},\ \min(\ \cdots\ \min(n_{j1},\ldots,n_{jb_j}, n_j)\cdots)\big)\Big).$$

**b.** Split the siblings at each depth into those to the left of the path (already evaluated) and those to the right (not yet explored), and let $l_i$, $r_i$ be their minimum if $n_{i-1}$ is a MIN node and their maximum if it is a MAX node (an empty set gives $+\infty$ for a min and $-\infty$ for a max). Then

$$n_1 = \min\Big(l_2, r_2,\ \max\big(l_3, r_3,\ \min(l_4, r_4,\ \cdots\ \min(l_j, r_j, n_j)\cdots)\big)\Big).$$

**c.** Let

$$\beta = \min\{\, l_i : i \le j,\ n_{i-1} \text{ is a MIN node} \,\} = \min(l_2, l_4, \ldots, l_j).$$

*Claim:* if $n_j \ge \beta$, then $n_1$ does not depend on the exact value of $n_j$ (nor on any $r_i$ through it): any value $x \ge \beta$ of $n_j$ gives the same $n_1$.

*Proof.* Every map $y \mapsto \min(c, y)$ or $y \mapsto \max(c, y)$ is a "clamp" $y \mapsto \min(H, \max(L, y))$, and a composition of clamps is again a clamp (possibly constant, when $L \ge H$). Let $i$ be a MIN level with $l_i = \beta$, and write the value of $n_i$ as a function of $x = n_j$: $n_i = g(x) = \min(H, \max(L, x))$, a nondecreasing function. Then $n_{i-1} = \min(l_i, r_i, g(x))$, and there are two cases for $x = \beta$.
- If $g(\beta) \ge l_i$, then $g(x) \ge l_i$ for every $x \ge \beta$, and $n_{i-1} = \min(l_i, r_i)$ does not depend on $x$.
- If $g(\beta) < l_i = \beta$, then $g(\beta) < \beta \le \max(L, \beta)$, so the upper clamp is active: $g(\beta) = H$, and $g(x) = H$ for every $x \ge \beta$; again $n_{i-1}$ does not depend on $x$.

Since $n_1$ depends on $x$ only through $n_{i-1}$, it is the same for every $x \ge \beta$, whatever the $r_i$. $\square$

Hence, to affect $n_1$, the value of $n_j$ must be strictly less than $\beta$, the smallest of the $l_i$ at the MIN levels. This is exactly the alpha–beta test: when, at the MAX node $n_j$, a child gives $n_j \ge v$ with $v \ge \beta$, the remaining children of $n_j$ can be pruned. (If the root, a MAX node above $n_1$, is taken into account, the same reasoning gives the familiar window: only values in $(\alpha, \beta)$ can matter.)

**d.** If $n_j$ is a MIN node, the argument is the mirror image: with

$$\alpha = \max\{\, l_i : n_{i-1} \text{ is a MAX node} \,\},$$

the value of $n_j$ affects $n_1$ only if $n_j > \alpha$, so when a child of $n_j$ shows $n_j \le v$ with $v \le \alpha$, the remaining children of $n_j$ can be pruned.
