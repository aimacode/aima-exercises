Yes, for a fixed observation sequence $\mathbf{e}_{1:t}$. I write the noisy filtered probability of location $x$ as a sum over the state paths $x_{0:t}$ that end in $x$,

$$P(X_t = x \mid \mathbf{e}_{1:t}) = \alpha \sum_{x_{0:t}:\ x_t = x} P(x_0)\prod_{k=1}^t P(x_k \mid x_{k-1})\,\epsilon^{d_k}(1-\epsilon)^{4-d_k}\ ,$$

where $d_k$ is the number of bits of $\mathbf{e}_k$ that are wrong for location $x_k$. Paths consistent with all observations ($d_k = 0$ for all $k$) are those with nonzero probability under perfect sensing, and by hypothesis they all end in the same location $x^*$; their total weight is $c\,(1-\epsilon)^{4t}$, with $c > 0$ independent of $\epsilon$. Any other path has at least one wrong bit. Since the paths are finitely many, their total weight is at most $C\epsilon$ for some constant $C$, and hence

$$P(X_t = x^* \mid \mathbf{e}_{1:t}) \ge \frac{c(1-\epsilon)^{4t}}{c(1-\epsilon)^{4t} + C\epsilon}\ ,$$

which tends to 1 as $\epsilon \to 0$. Thus, for $\epsilon$ small enough $x^*$ has probability above 1/2, i.e., it is the most probable location. Note, however, that the threshold depends on the sequence: $C$ grows with the number of inconsistent paths (exponentially in $t$), and therefore a single $\epsilon$ may not work for all sequences.

As an example, take the maze whose free squares are the rows `.....`, `.#.#.`, `.....` (13 squares, numbered by (row, column) from (1,1)), a uniform prior, and a robot that walks along $(1,1), (1,2), (1,3), (2,3)$. With perfect sensing the wall readings leave only $(2,3)$, and with noisy sensing the filtered probability of $(2,3)$ is 0.7207 for $\epsilon = 0.2$, 0.8569 for $\epsilon = 0.1$, 0.9851 for $\epsilon = 0.01$ and 0.9985 for $\epsilon = 0.001$, the largest of all squares in each case.
