It is complete whenever $0 \le w \lt 2$. $w=0$ gives $f(n) = 2g(n)$. This behaves exactly like uniform-cost search&mdash;the factor of two makes no difference in the *ordering* of the nodes. $w=1$ gives A\* search. $w=2$ gives $f(n) = 2h(n)$, i.e., greedy best-first search. We also have

$$f(n) = (2-w)[g(n) + \frac{w}{2-w}h(n)]$$

which behaves exactly like A\* search with a heuristic $\frac{w}{2-w}h(n)$. For $w\leq 1$, this is always less than or equal to $h(n)$ and hence admissible, provided $h(n)$ is itself admissible, so the algorithm is optimal for $0 \le w \le 1$.
