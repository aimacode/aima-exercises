**a.** Each world $\omega$ is a complete assignment of values to $X_1,\ldots,X_n$, so distinct worlds are mutually exclusive, and $\phi$ is true exactly in the worlds $\omega\in\phi$, i.e., $\phi$ is equivalent to the disjunction of those worlds. By induction on the number of worlds, using the axiom $P(a \lor b) = P(a) + P(b) - P(a \land b)$ with $P(a \land b) = 0$ for mutually exclusive $a$ and $b$,

$$P(\phi) = P\Big(\bigvee_{\omega\in\phi} \omega\Big) = \sum_{\omega\in\phi} P(\omega)\ .$$

**b.** The propositions $X_i = x_i$, for the values $x_i$ of $X_i$, are mutually exclusive, and their disjunction is true in every world; so, by part (a), each world is counted exactly once and

$$\sum_{x_i}P(X_i = x_i) = \sum_{\omega\in\Omega} P(\omega) = 1\ .$$
