In the network, $B$ and $M$ are roots, $I$ has the parents $B$ and $M$, $G$ has the parents $B$, $I$ and $M$, and $J$ has the parent $G$.

**a.** (i) No: $B$ and $M$ are independent, but $I$ depends on both. (ii) Yes: $J$ is independent of its non-descendants, $I$ among them, given its parent $G$. (iii) Yes: the Markov blanket of $M$ is $\{B, I, G\}$ (its children $I$ and $G$ and their other parents), and $J$ is not in it, so given $G$, $B$ and $I$, $M$ is independent of $J$.

**b.** By the chain rule of the network,

$$P(b, i, m, \lnot g, j) = P(b) P(m) P(i \mid b, m) P(\lnot g \mid b, i, m) P(j \mid \lnot g) = 0.9 \cdot 0.1 \cdot 0.9 \cdot 0.1 \cdot 0 = 0,$$

since nobody goes to jail without being found guilty.

**c.** Summing over $G$,

$$P(j \mid b, i, m) = P(j \mid g) P(g \mid b, i, m) + P(j \mid \lnot g) P(\lnot g \mid b, i, m) = 0.9 \cdot 0.9 + 0 \cdot 0.1 = 0.81.$$

**d.** The CPT of $G$ gives $P(g \mid \lnot i, B, M) = 0$ for all the values of $B$ and $M$: one who is not indicted cannot be found guilty. Hence $G$ is independent of $B$ and $M$ in the context $I = false$. (Similarly, $J$ is false whenever $G$ is false, but $J$ has no other parent, so this gives no further independence.)

**e.** A presidential pardon $P$ is possible only for someone found guilty, and it is more likely when the prosecution was politically motivated (or, for a politician, when the president is of the same party); hence $P$ has the parents $G$ and $M$. A pardon prevents the jail sentence, so $J$ gets $P$ as a second parent, with $P(j \mid g, p) = 0$ (or small) and $P(j \mid g, \lnot p) = 0.9$ as before. The new network has the arcs $G \to P$, $M \to P$ and $P \to J$, in addition to the old ones.
