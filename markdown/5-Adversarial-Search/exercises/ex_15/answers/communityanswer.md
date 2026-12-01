Consider a game tree of uniform branching factor $b$ and depth $m$ in which the moves are perfectly ordered, i.e., at each MAX node the children are sorted by decreasing minimax value and at each MIN node by increasing value, so that the first child of every node has the value of the node. I use the version of the book, in which MAX-VALUE returns as soon as $v \ge \beta$ and MIN-VALUE as soon as $v \le \alpha$. I rely on the following property of alpha–beta, which is the basis of its correctness: if a node of minimax value $V$ is searched with window $(\alpha,\beta)$, the value $v$ returned satisfies $v \le \alpha$ if $V \le \alpha$, $v \ge \beta$ if $V \ge \beta$, and $v = V$ otherwise.

Every node searched falls in one of three cases, according to the position of its value $V$ with respect to its window:

- PV: $\alpha < V < \beta$;
- CUT: the value is beyond the bound of the player to move, i.e., $V \ge \beta$ at a MAX node or $V \le \alpha$ at a MIN node;
- ALL: the value is beyond the bound of the opponent, i.e., $V \le \alpha$ at a MAX node or $V \ge \beta$ at a MIN node.

The root is searched with $(-\infty, +\infty)$ and is therefore PV. I claim that, below a node of each case, alpha–beta searches the following children (the argument is for a MAX node; the MIN case is symmetric).

- PV node: its first child has value $V$ (by the ordering) and the same window, hence is PV, and returns $V$; then $\alpha$ becomes $V$, and every other child, a MIN node of value $V' \le V = \alpha$, is CUT. All $b$ children are searched, since no child returns a value $\ge \beta > V$.
- CUT node ($V \ge \beta$): its first child has value $V \ge \beta$ and window $(\alpha,\beta)$; as a MIN node it is ALL, and by the property above it returns a value $\ge \beta$, after which the node returns at once. Only one child is searched.
- ALL node ($V \le \alpha$): every child has value $V' \le V \le \alpha$; hence no child returns a value $\ge \beta$, $\alpha$ is never raised, every child is searched with the window $(\alpha,\beta)$, and, being a MIN node with value $\le \alpha$, every child is CUT. All $b$ children are searched.

Let $P(h)$, $C(h)$ and $A(h)$ be the numbers of leaves examined below a PV, CUT and ALL node of height $h$; then $P(0)=C(0)=A(0)=1$ and

$$
P(h) = P(h-1) + (b-1)\,C(h-1), \qquad C(h) = A(h-1), \qquad A(h) = b\,C(h-1).
$$

The last two give $C(h) = b\,C(h-2)$ with $C(0)=C(1)=1$, i.e., $C(h) = b^{\lfloor h/2\rfloor}$ and $A(h) = b^{\lceil h/2\rceil}$, and then one checks by induction that

$$
P(h) = b^{\lceil h/2\rceil} + b^{\lfloor h/2\rfloor} - 1 ,
$$

since $P(1) = b$ and the right-hand side increases from $h-1$ to $h$ by $(b-1)\,b^{\lfloor (h-1)/2\rfloor}$ (for $h=2k$ the floor term grows from $b^{k-1}$ to $b^{k}$, for $h=2k+1$ the ceiling term grows from $b^{k}$ to $b^{k+1}$). The root examines, therefore, $b^{\lceil m/2\rceil} + b^{\lfloor m/2\rfloor} - 1$ leaves. The same recurrences, applied from the root downwards (the case of a node does not depend on $m$), show that alpha–beta searches $b^{\lceil j/2\rceil} + b^{\lfloor j/2\rfloor} - 1 \le 2\,b^{\lceil j/2\rceil}$ nodes at depth $j$, and summing over $j = 0,\ldots,m$ gives at most $4\,\frac{b}{b-1}\, b^{\lceil m/2\rceil} \le 8\sqrt{b}\, b^{m/2}$ nodes for $b \ge 2$. Since the work per node is constant, the running time is $O(b^{m/2})$.
