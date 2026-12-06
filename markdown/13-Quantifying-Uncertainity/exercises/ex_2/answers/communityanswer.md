Let $X$ be a discrete random variable with values $x_1, x_2, \ldots$ (finitely or countably many). The axioms are $0 \leq P(\omega) \leq 1$, $\sum_{\omega \in \Omega} P(\omega) = 1$, and $P(\phi) = \sum_{\omega \in \phi} P(\omega)$ for any proposition $\phi$.

Every possible world $\omega$ assigns to $X$ exactly one value, so the events $X = x_i$ are pairwise disjoint and their union is $\Omega$: they partition the sample space. Therefore

$$\sum_i P(X = x_i) = \sum_i \sum_{\omega \in (X = x_i)} P(\omega) = \sum_{\omega \in \Omega} P(\omega) = 1 .$$

The middle step regroups the terms of a sum of nonnegative numbers, which is allowed also when there are countably many of them.
