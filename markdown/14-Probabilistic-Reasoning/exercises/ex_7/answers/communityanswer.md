In network (a), $G_{mother}$ and $G_{father}$ are the parents of $G_{child}$, and each $G$ is the parent of its $H$; network (b) also has arcs from $H_{mother}$ and $H_{father}$ to $H_{child}$; in network (c), $G_{child}$ has no parents, and $H_{child}$ has the parents $G_{child}$, $H_{mother}$ and $H_{father}$.

**a.** Only network (c): there the three genes are root nodes, and the only paths between them go through $H_{child}$, where the arrows meet head to head; hence they are independent. In (a) and (b) $G_{child}$ depends on the genes of the parents.

**b.** Networks (a) and (b). The hypothesis says that the gene of the child depends on those of the parents, and that the handedness of a person depends only on his gene. Network (a) says exactly this; network (b) says less (the arcs from the parents' handedness to the child's are not needed), but none of its independence claims contradicts the hypothesis. Network (c) claims that the child's gene is independent of the parents' genes, which contradicts it.

**c.** Network (a), since it encodes all the independences of the hypothesis and needs fewer parameters than (b).

**d.** The gene is inherited from either parent with probability $1/2$, and flipped with probability $m$; hence

| $G_{mother}$ | $G_{father}$ | $P(G_{child} = l)$ | $P(G_{child} = r)$ |
|---|---|---|---|
| $l$ | $l$ | $1-m$ | $m$ |
| $l$ | $r$ | $\frac{1}{2}$ | $\frac{1}{2}$ |
| $r$ | $l$ | $\frac{1}{2}$ | $\frac{1}{2}$ |
| $r$ | $r$ | $m$ | $1-m$ |

(with mixed parents, $\frac{1}{2}(1-m) + \frac{1}{2}m = \frac{1}{2}$). The parameter $s$ appears only in the CPTs of the $H$ nodes, $P(H = x \mid G = x) = s$.

**e.** Conditioning on the parents, whose genes are independent,

$$P(G_{child} = l) = q^2 (1-m) + 2 q (1-q) \tfrac{1}{2} + (1-q)^2 m = q + m - 2mq.$$

For instance, with $m = 0.05$ it is 0.14 for $q = 0.1$, 0.5 for $q = 0.5$ and 0.77 for $q = 0.8$.

**f.** At equilibrium $P(G_{child} = l) = q$, i.e., $q = q + m - 2mq$, which gives $m(1 - 2q) = 0$, and since $m > 0$, $q = \frac{1}{2}$. Then $P(H = l) = sq + (1-s)(1-q) = \frac{1}{2}$ for every $s$, so half the population would be left-handed; in humans the left-handed are about 10%, and therefore the hypothesis must be wrong (e.g., the gene may be dominant, or handedness may depend on more than one gene and on the environment).
